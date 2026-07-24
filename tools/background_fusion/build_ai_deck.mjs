import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const projectRoot = path.resolve(__dirname, "..", "..");

const root = process.env.SLIDE_DIR || path.join(projectRoot, "output", "演示文稿2");
const inputDir = path.join(root, "融合后单页_AI超分4K");
const finalPptx = path.join(root, "幻灯片_背景融合版_AI超分4K.pptx");
const qaDir = path.join(
  root,
  "work",
  "presentations",
  "background-fusion",
  "qa-ai",
);
const slideWidth = 2560;
const slideHeight = 1440;

function slideNumber(name) {
  const match = name.match(/幻灯片(\d+)_融合_AI超分4K\.png$/i);
  return match ? Number(match[1]) : Number.POSITIVE_INFINITY;
}

async function writeBlob(filePath, blob) {
  await fs.writeFile(filePath, new Uint8Array(await blob.arrayBuffer()));
}

async function main() {
  await fs.mkdir(qaDir, { recursive: true });
  const files = (await fs.readdir(inputDir))
    .filter((name) => /^幻灯片\d+_融合_AI超分4K\.png$/i.test(name))
    .sort((a, b) => slideNumber(a) - slideNumber(b));
  if (files.length === 0) {
    throw new Error("No AI-upscaled slide images were found.");
  }

  const presentation = Presentation.create({
    slideSize: { width: slideWidth, height: slideHeight },
  });

  for (const file of files) {
    const slide = presentation.slides.add();
    slide.background.fill = "#EAF1FF";
    const bytes = await fs.readFile(path.join(inputDir, file));
    slide.images.add({
      blob: bytes.buffer.slice(
        bytes.byteOffset,
        bytes.byteOffset + bytes.byteLength,
      ),
      contentType: "image/png",
      alt: `Real-ESRGAN 超分辨率与文字保护层融合页面，原幻灯片 ${slideNumber(file)}`,
      fit: "fill",
      position: {
        left: 0,
        top: 0,
        width: slideWidth,
        height: slideHeight,
      },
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
        slideCanvas: `${slideWidth}x${slideHeight}`,
        embeddedAssets: "3840x2160 hybrid Real-ESRGAN",
        finalPptx,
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
