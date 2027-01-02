import { copyFileSync, mkdirSync } from "node:fs";
mkdirSync(new URL("../www", import.meta.url), { recursive: true });
for (const f of ["index.html", "icon.svg", "icon-192.png", "icon-512.png",
                 "manifest.webmanifest", "version.json"]) {
  copyFileSync(new URL("../../" + f, import.meta.url),
               new URL("../www/" + f, import.meta.url));
}
console.log("web assets copied to app/www");
