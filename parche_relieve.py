# Parche AC3 "relieve propio" para streets.gl (1-ene-2027). Uso: python3 parche_relieve.py <carpeta_inter_web>  (en ~/streetsgl_build)
# 1) Relieve: AC3ElevationFetcher lee teselas Terrarium (512 px, hasta z12) de teselas.ac3.org.co en vez de Esri (LERC).
# 2) Letra Inter (OFL) servida localmente desde /misc/fonts en vez de Google Fonts.
# 3) Atribución: Copernicus WorldDEM-30 en lugar de "Powered by Esri".
# 4) SlippyEndpointTemplate (mapa 2D al alejarse) queda configurable en Config.ts (ver README).
import os, shutil, sys
inter = sys.argv[1] if len(sys.argv) > 1 else None

FETCHER = r'''import Config from "~/app/Config";
import Utils from "~/app/Utils";

// Relieve propio de AC3: teselas Terrarium (altura = R*256 + G + B/256 - 32768 m) de 512 px,
// hechas con Copernicus DEM GLO-30 y servidas por Martin en teselas.ac3.org.co.
// Reemplaza a EsriElevationFetcher. Devuelve, como aquel, 512x512 alturas para la tesela (x, y, zoom).
// Por encima de Config.TerrainMaxZoom se toma la tesela madre y se interpola (bilineal).
export default class AC3ElevationFetcher {
	private static readonly Size: number = 512;
	private static readonly CacheSize: number = 64;
	private static cache: Map<string, Promise<Float32Array>> = new Map();

	public static async fetch(x: number, y: number, zoom: number): Promise<Float32Array> {
		const size = this.Size;
		const maxZoom = Config.TerrainMaxZoom;

		if (zoom <= maxZoom) {
			const tile = await this.getTile(x, y, zoom);
			return tile.slice();
		}

		const factor = 2 ** (zoom - maxZoom);
		const parentX = Math.floor(x / factor);
		const parentY = Math.floor(y / factor);
		const parent = await this.getTile(parentX, parentY, maxZoom);
		const output = new Float32Array(size * size);
		const offsetX = (x - parentX * factor) * size / factor;
		const offsetY = (y - parentY * factor) * size / factor;
		const max = size - 1;

		for (let j = 0; j < size; j++) {
			const sy = Math.min(max, Math.max(0, offsetY + (j + 0.5) / factor - 0.5));
			const y0 = Math.floor(sy);
			const y1 = Math.min(max, y0 + 1);
			const fy = sy - y0;

			for (let i = 0; i < size; i++) {
				const sx = Math.min(max, Math.max(0, offsetX + (i + 0.5) / factor - 0.5));
				const x0 = Math.floor(sx);
				const x1 = Math.min(max, x0 + 1);
				const fx = sx - x0;
				const a = parent[y0 * size + x0] * (1 - fx) + parent[y0 * size + x1] * fx;
				const b = parent[y1 * size + x0] * (1 - fx) + parent[y1 * size + x1] * fx;

				output[j * size + i] = a * (1 - fy) + b * fy;
			}
		}

		return output;
	}

	private static getTile(x: number, y: number, zoom: number): Promise<Float32Array> {
		const key = `${zoom}/${x}/${y}`;
		const cached = this.cache.get(key);

		if (cached) {
			this.cache.delete(key);
			this.cache.set(key, cached);
			return cached;
		}

		const promise = this.loadAndDecode(x, y, zoom).catch((error): Float32Array => {
			console.error(error);
			this.cache.delete(key);
			return new Float32Array(this.Size * this.Size);
		});

		this.cache.set(key, promise);

		while (this.cache.size > this.CacheSize) {
			this.cache.delete(this.cache.keys().next().value);
		}

		return promise;
	}

	private static async loadAndDecode(x: number, y: number, zoom: number): Promise<Float32Array> {
		const size = this.Size;
		const url = Utils.resolveEndpointTemplate({
			template: Config.TerrainEndpointTemplate,
			values: {x, y, z: zoom}
		});
		const response = await fetch(url);

		// 204/404: tesela sin datos (mar o fuera de Colombia) -> altura 0
		if (response.status === 204 || response.status === 404) {
			return new Float32Array(size * size);
		}

		if (response.status !== 200) {
			throw new Error(`Failed to load tile from ${url}`);
		}

		const blob = await response.blob();
		const bitmap = await createImageBitmap(blob, {premultiplyAlpha: 'none', colorSpaceConversion: 'none'});
		const OffscreenCanvasClass = (self as any).OffscreenCanvas;
		const canvas: any = OffscreenCanvasClass ? new OffscreenCanvasClass(size, size) : document.createElement('canvas');
		canvas.width = size;
		canvas.height = size;

		const ctx = canvas.getContext('2d', {willReadFrequently: true});
		ctx.imageSmoothingEnabled = false;
		ctx.drawImage(bitmap, 0, 0, size, size);
		bitmap.close();

		const pixels: Uint8ClampedArray = ctx.getImageData(0, 0, size, size).data;
		const output = new Float32Array(size * size);

		for (let i = 0; i < size * size; i++) {
			output[i] = pixels[i * 4] * 256 + pixels[i * 4 + 1] + pixels[i * 4 + 2] / 256 - 32768;
		}

		return output;
	}
}
'''

COPERNICUS = ("produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 "
              "provided under COPERNICUS by the European Union and ESA; all rights reserved")
LIABILITY = ("The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability "
             "for any use of the Copernicus WorldDEM-30")

def cambiar(p, viejo, nuevo, marca):
    t = open(p).read()
    if marca in t:
        return
    assert t.count(viejo) == 1, f"{p}: no encuentro el texto a cambiar"
    open(p, "w").write(t.replace(viejo, nuevo, 1))

open("src/app/terrain/AC3ElevationFetcher.ts", "w").write(FETCHER)

for p in ["src/app/terrain/TerrainHeightLoader.ts", "src/app/terrain/tile-source/HeightTileSource.ts"]:
    t = open(p).read()
    t = t.replace('import EsriElevationFetcher from "~/app/terrain/EsriElevationFetcher";',
                  'import AC3ElevationFetcher from "~/app/terrain/AC3ElevationFetcher";')
    t = t.replace("EsriElevationFetcher.fetch(", "AC3ElevationFetcher.fetch(")
    assert "EsriElevationFetcher" not in t, p
    open(p, "w").write(t)

cambiar("src/app/Config.ts",
        "\tSlippyEndpointTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',",
        "\t// Mapa 2D que se ve al alejarse mucho (modo slippy). Ver README de relieve: sigue siendo externo.\n"
        "\tSlippyEndpointTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',\n"
        "\t// Relieve propio de AC3 (Copernicus DEM GLO-30, Terrarium 512 px, z0-12)\n"
        "\tTerrainEndpointTemplate: 'https://teselas.ac3.org.co/relieve_terreno/{z}/{x}/{y}',\n"
        "\tTerrainMaxZoom: 12,",
        "TerrainEndpointTemplate")

cambiar("src/index.html",
        '        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap" rel="stylesheet">\n',
        '        <style>\n'
        '            /* Inter 4.1 (SIL Open Font License 1.1), servida localmente: /misc/fonts/LICENSE.txt */\n'
        '            @font-face { font-family: "Inter"; font-style: normal; font-weight: 400; font-display: swap; src: url("/misc/fonts/Inter-Regular.woff2") format("woff2"); }\n'
        '            @font-face { font-family: "Inter"; font-style: normal; font-weight: 600; font-display: swap; src: url("/misc/fonts/Inter-SemiBold.woff2") format("woff2"); }\n'
        '            @font-face { font-family: "Inter"; font-style: normal; font-weight: 700; font-display: swap; src: url("/misc/fonts/Inter-Bold.woff2") format("woff2"); }\n'
        '        </style>\n',
        "/misc/fonts/Inter-Regular.woff2")

# Atribución visible corta (el texto completo no cabe en pantallas pequeñas y tapaba la fecha de los datos);
# el aviso completo de Copernicus (Art. 6b y 6c de la licencia) va como texto emergente y en el panel «Información».
cambiar("src/app/ui/components/LegalAttributionPanel/LegalAttributionPanel.tsx",
        "© <span>Powered by Esri</span>",
        "<a href={'https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM'} target={'_blank'}"
        " title={'" + COPERNICUS + " " + LIABILITY + "'}>"
        "Relieve: Copernicus WorldDEM-30 © DLR e.V., © Airbus</a>",
        "Copernicus WorldDEM-30")

cambiar("src/app/ui/components/InfoModalPanel/InfoModalPanel.tsx",
        "\t\t<ModalCategoryContainer>\n\t\t\t<ModalCategory label={'Controles de teclado y mouse'}>",
        "\t\t<ModalCategoryContainer>\n"
        "\t\t\t<ModalCategory label={'Datos y licencias'}>\n"
        "\t\t\t\t<ModalPar isSmall={true}>Mapa: © <ModalParAnchor href={'https://www.openstreetmap.org/copyright'}>colaboradores de OpenStreetMap</ModalParAnchor> (ODbL).</ModalPar>\n"
        "\t\t\t\t<ModalPar isSmall={true}>Relieve (AC3, a partir de <ModalParAnchor href={'https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM'}>Copernicus DEM GLO-30</ModalParAnchor>): " + COPERNICUS + ". " + LIABILITY + ".</ModalPar>\n"
        "\t\t\t\t<ModalPar isSmall={true}>Letra Inter © The Inter Project Authors (SIL Open Font License 1.1).</ModalPar>\n"
        "\t\t\t</ModalCategory>\n"
        "\t\t</ModalCategoryContainer>\n"
        "\t\t<ModalCategoryContainer>\n\t\t\t<ModalCategory label={'Controles de teclado y mouse'}>",
        "Datos y licencias")

if inter:
    d = "src/resources/misc/fonts"
    os.makedirs(d, exist_ok=True)
    for f in ["Inter-Regular.woff2", "Inter-SemiBold.woff2", "Inter-Bold.woff2", "LICENSE.txt"]:
        shutil.copy(os.path.join(inter, f), os.path.join(d, f))

t = open("src/index.html").read()
assert "fonts.googleapis" not in t
print("parche relieve ok")
