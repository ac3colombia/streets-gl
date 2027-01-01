import Config from "~/app/Config";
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
