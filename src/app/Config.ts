import {SettingsSchema, SettingsSchemaRangeScale} from "~/app/settings/SettingsSchema";

const Config = {
	TileSize: /*40075016.68 / (1 << 16)*/ 611.4962158203125,
	MaxConcurrentTiles: 150,
	MaxTilesPerWorker: 1,
	WorkersCount: Math.min(4, navigator.hardwareConcurrency),
	StartPosition: {lat: 4.6381, lon: -74.0841, pitch: 45, yaw: 0, distance: 2000},
	MinCameraDistance: 10,
	MaxCameraDistance: 4000,
	SlippyMapTransitionDuration: 400,
	MinFreeCameraHeight: 10,
	CameraZoomSmoothing: 0.4,
	CameraZoomSpeed: 0.0005,
	CameraZoomTrackpadFactor: 4,
	MinCameraPitch: 5,
	MaxCameraPitch: 89.99,
	MinFreeCameraPitch: -89.99,
	MaxFreeCameraPitch: 89.99,
	GroundCameraSpeed: 400,
	GroundCameraSpeedFast: 1200,
	FreeCameraSpeed: 400,
	FreeCameraSpeedFast: 1200,
	FreeCameraRotationSensitivity: 0.00002,
	FreeCameraYawSpeed: 0.8,
	FreeCameraPitchSpeed: 0.8,
	MinTexturedRoofArea: 50,
	MaxTexturedRoofAABBArea: 2e6,
	BuildingSmoothNormalsThreshold: 30,
	LightTransitionDuration: 1,
	OverpassRequestTimeout: 30000,
	CameraFOVZoomFactor: 2,
	CSMShadowCameraNear: 1,
	CSMShadowCameraFar: 20000,
	TerrainRingCount: 6,
	TerrainRingSegmentCount: 64,
	TerrainRingSizeZoom: 13,
	TerrainRingSize: 40075016.68 / (1 << 13),
	TerrainMaskResolution: 32,
	TerrainNormalMixRange: [10000, 14500],
	TerrainUsageTextureSize: 512,
	TerrainUsageTexturePadding: 3,
	TerrainUsageSDFPasses: 3,
	TerrainDetailUVScale: 64,
	SlippyMapMinZoom: 0,
	SlippyMapMaxZoom: 16,
	SlippyMapZoomFactor: 0.001,
	SlippyMapFetchBatchSize: 4,
	SettingsSchema: {
		fov: {
			label: 'Campo de visión vertical',
			selectRange: [5, 120, 1],
			selectRangeDefault: 40,
			category: 'general'
		},
		labels: {
			label: 'Etiquetas de texto',
			status: ['off', 'on'],
			statusLabels: ['Desactivado', 'Activado'],
			statusDefault: 'on',
			category: 'general'
		},
		terrainHeight: {
			label: 'Relieve del terreno',
			status: ['off', 'on'],
			statusLabels: ['Desactivado', 'Activado'],
			statusDefault: 'on',
			category: 'general'
		},
		/*airTraffic: {
			label: 'Tráfico aéreo en tiempo real',
			status: ['off', 'on'],
			statusLabels: ['Desactivado', 'Activado'],
			statusDefault: 'on',
			category: 'general'
		},*/
		shadows: {
			label: 'Sombras',
			status: ['off', 'low', 'medium', 'high'],
			statusLabels: ['Desactivadas', 'Bajas', 'Medias', 'Altas'],
			statusDefault: 'medium',
			category: 'graphics'
		},
		taa: {
			label: 'TAA',
			status: ['off', 'on'],
			statusLabels: ['Desactivado', 'Activado'],
			statusDefault: 'on',
			category: 'graphics'
		},
		dof: {
			label: 'Profundidad de campo',
			status: ['off', 'low', 'high'],
			statusLabels: ['Desactivado', 'Calidad baja', 'Calidad alta'],
			statusDefault: 'off',
			category: 'graphics'
		},
		dofAperture: {
			label: 'Apertura',
			parent: 'dof',
			parentStatusCondition: ['low', 'high'],
			selectRange: [0.001, 1, 0.001],
			selectRangeDefault: 0.01,
			selectRangeScale: SettingsSchemaRangeScale.Logarithmic,
			category: 'graphics'
		},
		dofMode: {
			label: 'Modo de enfoque',
			parent: 'dof',
			parentStatusCondition: ['low', 'high'],
			status: ['center', 'cursor'],
			statusLabels: ['Centro de la pantalla', 'Posición del cursor'],
			statusDefault: 'center',
			category: 'graphics'
		},
		bloom: {
			label: 'Resplandor (bloom)',
			status: ['off', 'on'],
			statusLabels: ['Desactivado', 'Activado'],
			statusDefault: 'on',
			category: 'graphics'
		},
		ssr: {
			label: 'Reflejos (SSR)',
			status: ['off', 'low', 'high'],
			statusLabels: ['Desactivado', 'Calidad baja', 'Calidad alta'],
			statusDefault: 'off',
			category: 'graphics'
		},
		ssao: {
			label: 'Oclusión ambiental (SSAO)',
			status: ['off', 'on'],
			statusLabels: ['Desactivado', 'Activado'],
			statusDefault: 'on',
			category: 'graphics'
		}
	} as SettingsSchema,
	OverpassEndpoints: [
		{url: 'https://overpass.ac3.org.co/api/interpreter', isEnabled: true},
		{url: 'https://overpass-api.de/api/interpreter', isEnabled: false},
		{url: 'https://overpass.openstreetmap.ru/cgi/interpreter', isEnabled: false},
		{url: 'https://overpass.kumi.systems/api/interpreter', isEnabled: false}
	],
	TileServerEndpoint: self.location.origin + '/tiles',
	// Mapa 2D que se ve al alejarse mucho (modo slippy). Ver README de relieve: sigue siendo externo.
	SlippyEndpointTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
	// Relieve propio de AC3 (Copernicus DEM GLO-30, Terrarium 512 px, z0-12)
	TerrainEndpointTemplate: 'https://teselas.ac3.org.co/relieve_terreno/{z}/{x}/{y}',
	TerrainMaxZoom: 12,
	TilesEndpointTemplate: self.location.origin + '/tiles/vector/{z}/{x}/{y}'
};

export default Config;
