import { buildIslands } from "@framework/ui/vite/island";

await buildIslands({
	app: "openledger",
	root: import.meta.dirname,
	entries: {
		"openledger.bom_browser": "src/bom_browser/index.js",
		"openledger.plant_builder": "src/plant_builder/index.js",
		"openledger.project_costing": "src/project_costing/index.js",
		"openledger.project_overview": "src/project_overview/index.js",
	},
	production: process.argv.includes("--production"),
	watch: process.argv.includes("--watch"),
});
