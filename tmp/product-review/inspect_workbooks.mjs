import fs from "node:fs/promises";
import path from "node:path";
import { FileBlob, SpreadsheetFile } from "@oai/artifact-tool";

const inputs = process.argv.slice(2);
for (const input of inputs) {
  const blob = await FileBlob.load(input);
  const workbook = await SpreadsheetFile.importXlsx(blob);
  const summary = await workbook.inspect({
    kind: "workbook,sheet,table,region",
    maxChars: 10000,
    tableMaxRows: 30,
    tableMaxCols: 20,
    tableMaxCellChars: 120,
  });
  console.log(`\n=== ${path.basename(input)} ===`);
  console.log(summary.ndjson);
  const sheets = await workbook.inspect({ kind: "sheet", include: "id,name", maxChars: 3000 });
  console.log(sheets.ndjson);
  const sheetNames = [];
  for (const line of sheets.ndjson.split("\n")) {
    try {
      const item = JSON.parse(line);
      if (item.name) sheetNames.push(item.name);
    } catch {}
  }
  for (const name of sheetNames) {
    const preview = await workbook.render({ sheetName: name, autoCrop: "all", scale: 1.5, format: "png" });
    const safe = `${path.basename(input, ".xlsx")}-${name}`.replace(/[^a-zA-Z0-9_-]+/g, "_");
    await fs.writeFile(`${safe}.png`, new Uint8Array(await preview.arrayBuffer()));
  }
}
