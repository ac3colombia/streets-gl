# Parche AC3 para streets.gl (29-dic-2026). Uso: python3 parche.py (en ~/streetsgl_build)
p="src/app/Config.ts";t=open(p).read()
if "ac3.org.co" not in t:
    t=t.replace("StartPosition: {lat: 40.76494, lon: -73.97860, pitch: 45, yaw: 0, distance: 2000}","StartPosition: {lat: 4.6381, lon: -74.0841, pitch: 45, yaw: 0, distance: 2000}",1)
    t=t.replace("\t\t{url: 'https://overpass-api.de/api/interpreter', isEnabled: true},","\t\t{url: 'https://overpass.ac3.org.co/api/interpreter', isEnabled: true},\n\t\t{url: 'https://overpass-api.de/api/interpreter', isEnabled: false},",1)
    t=t.replace("TileServerEndpoint: 'https://tiles.streets.gl',","TileServerEndpoint: self.location.origin + '/tiles',",1)
    t=t.replace("TilesEndpointTemplate: 'https://tiles.streets.gl/vector/{z}/{x}/{y}'","TilesEndpointTemplate: self.location.origin + '/tiles/vector/{z}/{x}/{y}'",1)
    assert t.count("ac3.org.co")==1 and t.count("self.location.origin")==2 and "4.6381" in t, "Config no cuadra"
    open(p,"w").write(t)
p="src/index.html";t=open(p).read()
if "ac3-menu" not in t:
    t=t.replace('        <script defer src="https://web3dsurvey.com/collector.js"></script>\n','        <script defer src="https://ac3colombia.github.io/menu/ac3-menu.js"></script>\n')
    t=t.replace("<title>Streets GL</title>","<title>Mapa 3D de Colombia · AC3 (Streets GL)</title>").replace('<html lang="en">','<html lang="es">')
    import re
    t=re.sub(r'\s*<meta http-equiv="origin-trial"[^>]*>','',t)
    assert "ac3-menu" in t and "web3dsurvey" not in t
    open(p,"w").write(t)
print("parche ok")
p="src/app/ui/components/LegalAttributionPanel/LegalAttributionPanel.tsx";t=open(p).read()
if "www.ac3.org.co" not in t:
    t=t.replace("target={'_blank'}>OpenStreetMap</a>","target={'_blank'}>OpenStreetMap</a> contributors",1)
    t=t.replace("© <span>Powered by Esri</span>","© <span>Powered by Esri</span>\n\t\t{' · '}\n\t\t<a href={'https://github.com/StrandedKitty/streets-gl'} target={'_blank'}>Streets GL</a> · <a href={'https://www.ac3.org.co/'} target={'_blank'}>AC3</a>",1)
    assert "contributors" in t and "www.ac3.org.co" in t
    open(p,"w").write(t)
print("atribucion ok")

# --- Buscador propio: Photon de AC3 (buscar.ac3.org.co) en lugar de Nominatim (29-dic-2026) ---
p="src/app/ui/components/SearchPanel/SearchPanel.tsx";t=open(p).read()
if "buscar.ac3.org.co" not in t:
    viejo_fetch='''	const nominatimURL = `https://nominatim.openstreetmap.org/search?q=${text}&format=jsonv2`;
	const response = await fetch(nominatimURL, {
		method: 'GET'
	});
	const jsonResponse = await response.json();
	const latLonMatch = parseLatLon(text);
'''
    nuevo_fetch='''	// Photon de AC3: GeoJSON, CORS abierto, 120 consultas/min por IP. Sesgo a la posición de la cámara.
	let photonURL = `https://buscar.ac3.org.co/api?q=${encodeURIComponent(text)}&lang=es&limit=6`;
	if (bias && isFinite(bias[0]) && isFinite(bias[1])) {
		photonURL += `&lat=${bias[0].toFixed(5)}&lon=${bias[1].toFixed(5)}&zoom=12&location_bias_scale=0.3`;
	}
	let features: any[] = [];
	try {
		const response = await fetch(photonURL, {
			method: 'GET'
		});
		const jsonResponse = await response.json();
		features = Array.isArray(jsonResponse?.features) ? jsonResponse.features : [];
	} catch (e) {
		console.error(e);
	}
	const latLonMatch = parseLatLon(text);
'''
    viejo_bucle='''	for (let i = 0; i < Math.min(6, jsonResponse.length); i++) {
		const entry = jsonResponse[i];

		results.push({
			id: entry.place_id.toString(),
			lat: parseFloat(entry.lat),
			lon: parseFloat(entry.lon),
			name: entry.display_name,
			type: `${entry.type}, ${entry.category}`,
		});
	}
'''
    nuevo_bucle='''	for (let i = 0; i < Math.min(6, features.length); i++) {
		const entry = features[i];
		const p = entry.properties ?? {};

		results.push({
			id: `${p.osm_type}${p.osm_id}-${i}`,
			lat: +entry.geometry.coordinates[1],
			lon: +entry.geometry.coordinates[0],
			name: photonDisplayName(p),
			type: [p.osm_value, p.osm_key].filter(Boolean).join(', '),
		});
	}
'''
    ayudante='''export function photonDisplayName(p: Record<string, any>): string {
	const street = [p.street, p.housenumber].filter(Boolean).join(' ');
	const parts = [p.name, street, p.city ?? p.county, p.state, p.country].filter(Boolean);
	return parts.filter((s, i) => parts.indexOf(s) === i).join(', ') || 'Lugar sin nombre';
}

async function searchByText(text: string, bias: [number, number] = null): Promise<SearchResult[]> {'''
    for a,b in [(viejo_fetch,nuevo_fetch),(viejo_bucle,nuevo_bucle),
                ("async function searchByText(text: string): Promise<SearchResult[]> {",ayudante),
                ('import React, {useCallback, useState} from "react";','import React, {useCallback, useContext, useState} from "react";\nimport {ActionsContext} from "~/app/ui/UI";'),
                ('''	const [currentResults, setCurrentResults] = useState<SearchResult[]>([]);
	const searchCallback = useCallback(debounce((value: string): void => {
		searchByText(value).then(r => {''','''	const actions = useContext(ActionsContext);
	const [currentResults, setCurrentResults] = useState<SearchResult[]>([]);
	const searchCallback = useCallback(debounce((value: string): void => {
		let bias: [number, number] = null;
		try {
			const c = actions.getControlsStateHash().split(',');
			bias = [+c[0], +c[1]];
		} catch (e) {
			bias = null;
		}
		searchByText(value, bias).then(r => {''')]:
        assert t.count(a)==1, "SearchPanel cambió: "+a[:60]
        t=t.replace(a,b)
    assert "nominatim" not in t
    open(p,"w").write(t)
p="src/app/ui/components/SavedPlacesModalPanel/SavedPlacesModalPanel.tsx";t=open(p).read()
if "buscar.ac3.org.co" not in t:
    a='''		const urlParams = new URLSearchParams({
			format: 'json',
			addressdetails: '1',
			lat: lat.toString(),
			lon: lon.toString()
		});

		fetch('https://nominatim.openstreetmap.org/reverse?' + urlParams.toString(), {
			method: 'GET'
		}).then(async response => {
			const data = await response.json();
'''
    b='''		const urlParams = new URLSearchParams({
			lat: lat.toString(),
			lon: lon.toString(),
			lang: 'es'
		});

		// Geocodificación inversa con el Photon de AC3; se adapta al formato que espera el resto del código
		fetch('https://buscar.ac3.org.co/reverse?' + urlParams.toString(), {
			method: 'GET'
		}).then(async response => {
			const photon = await response.json();
			const p = photon?.features?.[0]?.properties;
			const data: any = p ? {
				display_name: photonDisplayName(p),
				address: {state: p.state, country: p.country ?? 'Colombia', country_code: (p.countrycode ?? '').toLowerCase()}
			} : {error: true};
'''
    assert t.count(a)==1, "SavedPlacesModalPanel cambió"
    t=t.replace(a,b)
    a='import styles from \'./SavedPlacesModalPanel.scss\';'
    assert t.count(a)==1
    t=t.replace(a,a+'\nimport {photonDisplayName} from "~/app/ui/components/SearchPanel/SearchPanel";')
    assert "nominatim" not in t
    open(p,"w").write(t)
print("buscador ok")

# --- Enlace de «copiar» de un lugar guardado: este sitio, no streets.gl ---
p="src/app/ui/components/SavedPlacesModalPanel/SavedPlace.tsx";t=open(p).read()
if "self.location.origin" not in t:
    a="const URLBase = 'https://streets.gl/#'"
    assert t.count(a)==1, "SavedPlace cambió"
    t=t.replace(a,"const URLBase = self.location.origin + '/#'")
    open(p,"w").write(t)

# --- Tesela vectorial que no existe (404: solo agua, se omitió) = tesela vacía, sin error en consola ---
p="src/lib/tile-processing/vector/providers/PBFVectorFeatureProvider.ts";t=open(p).read()
if "status === 404" not in t:
    a='''		if (response.status !== 200) {
			throw new Error(`Failed to fetch tile: ${response.status}`);
		}
'''
    b='''		if (response.status === 404) {
			return PBFTileDecoder.decode({layers: []} as PBFTile, PBFTagTypesMap, size);
		}

		if (response.status !== 200) {
			throw new Error(`Failed to fetch tile: ${response.status}`);
		}
'''
    assert t.count(a)==1 and "PBFTagTypesMap" in t, "PBFVectorFeatureProvider cambió"
    t=t.replace(a,b)
    open(p,"w").write(t)
print("teselas faltantes ok")
