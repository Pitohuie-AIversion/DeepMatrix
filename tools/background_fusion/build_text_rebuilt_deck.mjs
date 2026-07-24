import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const projectRoot = path.resolve(__dirname, "..", "..");

const root = process.env.SLIDE_DIR || path.join(projectRoot, "output", "演示文稿2");
const workDir = path.join(root, "work", "presentations", "background-fusion");
const manifestPath = path.join(workDir, "text_manifest.json");
const qaDir = path.join(workDir, "qa-text-rebuilt");
const finalPptx = path.join(root, "幻灯片_背景融合版_AI文字重制.pptx");

async function writeBlob(filePath, blob) {
  await fs.writeFile(filePath, new Uint8Array(await blob.arrayBuffer()));
}

async function main() {
  await fs.mkdir(qaDir, { recursive: true });
  const manifest = JSON.parse(await fs.readFile(manifestPath, "utf8"));
  const [slideWidth, slideHeight] = manifest.slide_size;
  const presentation = Presentation.create({
    slideSize: { width: slideWidth, height: slideHeight },
  });

  for (const slideData of manifest.slides) {
    const slide = presentation.slides.add();
    slide.background.fill = "#EAF1FF";
    const backgroundBytes = await fs.readFile(slideData.background);
    slide.images.add({
      blob: backgroundBytes.buffer.slice(
        backgroundBytes.byteOffset,
        backgroundBytes.byteOffset + backgroundBytes.byteLength,
      ),
      contentType: "image/png",
      alt: `第 ${slideData.slide_number} 页高清融合底图`,
      fit: "fill",
      position: {
        left: 0,
        top: 0,
        width: slideWidth,
        height: slideHeight,
      },
    });

    slideData.items.forEach((item, itemIndex) => {
      const { style } = item;
      const shape = slide.shapes.add({
        geometry: "textbox",
        position: {
          left: style.left,
          top: style.top,
          width: style.width,
          height: style.height,
        },
        fill: "none",
        line: { fill: "none", width: 0 },
      });
      shape.name =
        `native-text-s${String(slideData.slide_number).padStart(2, "0")}` +
        `-${String(itemIndex + 1).padStart(3, "0")}`;
      shape.text = item.text;
      shape.text.style = {
        typeface: style.typeface,
        fontSize: style.fontSize,
        bold: style.bold,
        color: style.color,
        alignment: "left",
        verticalAlignment: "middle",
        wrap: "none",
        autoFit: "shrinkText",
        insets: { top: 0, right: 0, bottom: 0, left: 0 },
      };
    });
  }

  for (let index = 0; index < presentation.slides.items.length; index += 1) {
    const slide = presentation.slides.items[index];
    const sequence = String(index + 1).padStart(2, "0");
    await writeBlob(
      path.join(qaDir, `slide-${sequence}.png`),
      await presentation.export({ slide, format: "png", scale: 1 }),
    );
    await fs.writeFile(
      path.join(qaDir, `slide-${sequence}.layout.json`),
      await (await slide.export({ format: "layout" })).text(),
    );
  }

  await writeBlob(
    path.join(qaDir, "montage.webp"),
    await presentation.export({ format: "webp", montage: true, scale: 0.5 }),
  );
  const pptx = await PresentationFile.exportPptx(presentation);
  await pptx.save(finalPptx);
  const inspection = await presentation.inspect({
    kind: "slide,shape,text,image,layout",
    maxChars: 60000,
  });
  await fs.writeFile(path.join(qaDir, "inspection.ndjson"), inspection.ndjson);

  console.log(
    JSON.stringify({
      slideCount: manifest.slides.length,
      nativeTextBoxes: manifest.slides.reduce(
        (count, slide) => count + slide.items.length,
        0,
      ),
      finalPptx,
      qaDir,
    }),
  );
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
