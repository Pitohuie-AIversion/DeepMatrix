import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { createRequire } from "node:module";
import { FileBlob, Presentation, PresentationFile } from "@oai/artifact-tool";

const require = createRequire(import.meta.url);
let jpeg, PNG;
try {
  jpeg = require("jpeg-js");
  PNG = require("pngjs").PNG;
} catch {
  jpeg = require(
    "C:\\Users\\Administrator\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\node\\node_modules\\jpeg-js",
  );
  PNG = require(
    "C:\\Users\\Administrator\\.cache\\codex-runtimes\\codex-primary-runtime\\dependencies\\node\\node_modules\\pngjs",
  ).PNG;
}

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const projectRoot = path.resolve(__dirname, "..", "..");

const inputDir = process.env.SLIDE_DIR || path.join(projectRoot, "output", "演示文稿2");
const workDir = path.join(inputDir, "work", "presentations", "background-fusion");
const outputImages = path.join(inputDir, "融合后单页");
const qaDir = path.join(workDir, "qa");
const finalPptx = path.join(inputDir, "幻灯片_背景融合版.pptx");
const backgroundPath = path.join(inputDir, "背景.jpg");
const width = 1280;
const height = 720;

function smoothstep(edge0, edge1, value) {
  const t = Math.max(0, Math.min(1, (value - edge0) / (edge1 - edge0)));
  return t * t * (3 - 2 * t);
}

function naturalSlideNumber(name) {
  const match = name.match(/幻灯片(\d+)\.png$/i);
  return match ? Number(match[1]) : Number.POSITIVE_INFINITY;
}

function integralImage(values, w, h) {
  const stride = w + 1;
  const result = new Float64Array((w + 1) * (h + 1));
  for (let y = 0; y < h; y += 1) {
    let rowSum = 0;
    for (let x = 0; x < w; x += 1) {
      rowSum += values[y * w + x];
      result[(y + 1) * stride + x + 1] =
        result[y * stride + x + 1] + rowSum;
    }
  }
  return result;
}

function boxMean(integral, w, h, x, y, radius) {
  const stride = w + 1;
  const x0 = Math.max(0, x - radius);
  const y0 = Math.max(0, y - radius);
  const x1 = Math.min(w - 1, x + radius);
  const y1 = Math.min(h - 1, y + radius);
  const sum =
    integral[(y1 + 1) * stride + x1 + 1] -
    integral[y0 * stride + x1 + 1] -
    integral[(y1 + 1) * stride + x0] +
    integral[y0 * stride + x0];
  return sum / ((x1 - x0 + 1) * (y1 - y0 + 1));
}

async function blendSlide(slidePath, backgroundRaw, outputPath) {
  const decodedSlide = PNG.sync.read(await fs.readFile(slidePath));
  if (decodedSlide.width !== width || decodedSlide.height !== height) {
    throw new Error(`Unexpected slide size in ${slidePath}`);
  }
  const slideRaw = decodedSlide.data;

  const candidate = new Float32Array(width * height);
  for (let i = 0; i < width * height; i += 1) {
    const offset = i * 4;
    const r = slideRaw[offset];
    const g = slideRaw[offset + 1];
    const b = slideRaw[offset + 2];
    const min = Math.min(r, g, b);
    const max = Math.max(r, g, b);
    const chroma = max - min;
    const bright = smoothstep(205, 252, min);
    const neutral = 1 - smoothstep(14, 48, chroma);
    candidate[i] = bright * neutral;
  }

  const integral = integralImage(candidate, width, height);
  const out = Buffer.alloc(width * height * 4);
  for (let y = 0; y < height; y += 1) {
    for (let x = 0; x < width; x += 1) {
      const i = y * width + x;
      const offset = i * 4;
      const localWhite = boxMean(integral, width, height, x, y, 8);
      const region = smoothstep(0.28, 0.82, localWhite);
      const mix = 0.78 * candidate[i] * region;
      for (let c = 0; c < 3; c += 1) {
        out[offset + c] = Math.round(
          slideRaw[offset + c] * (1 - mix) +
            backgroundRaw[offset + c] * mix,
        );
      }
      out[offset + 3] = 255;
    }
  }

  await fs.writeFile(
    outputPath,
    PNG.sync.write({ width, height, data: out }, { colorType: 6 }),
  );
}

function resizeRgbaBilinear(source, sourceWidth, sourceHeight, targetWidth, targetHeight) {
  const output = Buffer.alloc(targetWidth * targetHeight * 4);
  for (let y = 0; y < targetHeight; y += 1) {
    const sourceY = ((y + 0.5) * sourceHeight) / targetHeight - 0.5;
    const y0 = Math.max(0, Math.floor(sourceY));
    const y1 = Math.min(sourceHeight - 1, y0 + 1);
    const fy = Math.max(0, sourceY - y0);
    for (let x = 0; x < targetWidth; x += 1) {
      const sourceX = ((x + 0.5) * sourceWidth) / targetWidth - 0.5;
      const x0 = Math.max(0, Math.floor(sourceX));
      const x1 = Math.min(sourceWidth - 1, x0 + 1);
      const fx = Math.max(0, sourceX - x0);
      const targetOffset = (y * targetWidth + x) * 4;
      for (let c = 0; c < 4; c += 1) {
        const p00 = source[(y0 * sourceWidth + x0) * 4 + c];
        const p10 = source[(y0 * sourceWidth + x1) * 4 + c];
        const p01 = source[(y1 * sourceWidth + x0) * 4 + c];
        const p11 = source[(y1 * sourceWidth + x1) * 4 + c];
        const top = p00 * (1 - fx) + p10 * fx;
        const bottom = p01 * (1 - fx) + p11 * fx;
        output[targetOffset + c] = Math.round(top * (1 - fy) + bottom * fy);
      }
    }
  }
  return output;
}

async function writeBlob(filePath, blob) {
  await fs.writeFile(filePath, new Uint8Array(await blob.arrayBuffer()));
}

async function main() {
  await fs.mkdir(outputImages, { recursive: true });
  await fs.mkdir(qaDir, { recursive: true });

  const files = (await fs.readdir(inputDir))
    .filter((name) => /^幻灯片\d+\.png$/i.test(name))
    .sort((a, b) => naturalSlideNumber(a) - naturalSlideNumber(b));
  if (files.length === 0) {
    throw new Error("No slide PNG files were found.");
  }

  const decodedBackground = jpeg.decode(await fs.readFile(backgroundPath), {
    useTArray: true,
    formatAsRGBA: true,
  });
  const backgroundRaw = resizeRgbaBilinear(
    decodedBackground.data,
    decodedBackground.width,
    decodedBackground.height,
    width,
    height,
  );

  const fusedPaths = [];
  for (const file of files) {
    const slideNo = naturalSlideNumber(file);
    const outputPath = path.join(
      outputImages,
      `幻灯片${String(slideNo).padStart(2, "0")}_融合.png`,
    );
    await blendSlide(path.join(inputDir, file), backgroundRaw, outputPath);
    fusedPaths.push({ slideNo, outputPath });
  }

  const presentation = Presentation.create({
    slideSize: { width, height },
  });

  for (const { slideNo, outputPath } of fusedPaths) {
    const slide = presentation.slides.add();
    slide.background.fill = "#EAF1FF";
    const bytes = await fs.readFile(outputPath);
    slide.images.add({
      blob: bytes.buffer.slice(
        bytes.byteOffset,
        bytes.byteOffset + bytes.byteLength,
      ),
      contentType: "image/png",
      alt: `原幻灯片 ${slideNo} 与蓝白渐变背景融合后的页面`,
      fit: "fill",
      position: { left: 0, top: 0, width, height },
    });
  }

  for (let index = 0; index < presentation.slides.items.length; index += 1) {
    const slide = presentation.slides.items[index];
    await writeBlob(
      path.join(qaDir, `slide-${String(index + 1).padStart(2, "0")}.png`),
      await presentation.export({ slide, format: "png", scale: 1 }),
    );
    await fs.writeFile(
      path.join(qaDir, `slide-${String(index + 1).padStart(2, "0")}.layout.json`),
      await (await slide.export({ format: "layout" })).text(),
    );
  }

  await writeBlob(
    path.join(qaDir, "整套总览.webp"),
    await presentation.export({ format: "webp", montage: true, scale: 1 }),
  );
  const pptx = await PresentationFile.exportPptx(presentation);
  await pptx.save(finalPptx);

  const inspection = await presentation.inspect({
    kind: "slide,image,layout",
    maxChars: 20000,
  });
  await fs.writeFile(path.join(qaDir, "inspection.ndjson"), inspection.ndjson);
  console.log(
    JSON.stringify(
      {
        slideCount: files.length,
        sourceFiles: files,
        finalPptx,
        outputImages,
        qaDir,
      },
      null,
      2,
    ),
  );
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
