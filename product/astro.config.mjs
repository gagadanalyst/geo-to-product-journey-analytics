import { defineConfig } from "astro/config";
import sitemap from "@astrojs/sitemap";

export default defineConfig({
  site: "https://gagadanalyst.github.io",
  base: "/geo-to-product-journey-analytics",
  integrations: [sitemap()]
});
