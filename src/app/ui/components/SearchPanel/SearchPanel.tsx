import React, {useCallback, useContext, useState} from "react";
import {ActionsContext} from "~/app/ui/UI";
import {debounce} from "~/app/ui/utils";
import SearchBar from "~/app/ui/components/SearchPanel/SearchBar";
import SearchResults from "~/app/ui/components/SearchPanel/SearchResults";
import styles from './SearchPanel.scss';
import parseLatLon from "~/app/ui/components/SearchPanel/parseLatLon";

interface SearchResult {
	id: string;
	lat: number;
	lon: number;
	name: string;
	type: string;
}

export function photonDisplayName(p: Record<string, any>): string {
	const street = [p.street, p.housenumber].filter(Boolean).join(' ');
	const parts = [p.name, street, p.city ?? p.county, p.state, p.country].filter(Boolean);
	return parts.filter((s, i) => parts.indexOf(s) === i).join(', ') || 'Lugar sin nombre';
}

async function searchByText(text: string, bias: [number, number] = null): Promise<SearchResult[]> {
	text = text.trim();

	const results: SearchResult[] = [];

	if (text.length === 0) {
		return results;
	}

	// Photon de AC3: GeoJSON, CORS abierto, 120 consultas/min por IP. Sesgo a la posición de la cámara.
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

	if (latLonMatch) {
		const [lat, lon] = latLonMatch;
		const name = `${lat}, ${lon}`;

		results.push({
			id: name,
			lat,
			lon,
			name,
			type: 'coordinates'
		});
	}

	for (let i = 0; i < Math.min(6, features.length); i++) {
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

	return results;
}

const SearchPanel: React.FC = () => {
	const actions = useContext(ActionsContext);
	const [currentResults, setCurrentResults] = useState<SearchResult[]>([]);
	const searchCallback = useCallback(debounce((value: string): void => {
		let bias: [number, number] = null;
		try {
			const c = actions.getControlsStateHash().split(',');
			bias = [+c[0], +c[1]];
		} catch (e) {
			bias = null;
		}
		searchByText(value, bias).then(r => {
			setCurrentResults(r);
		});
	}, 1000), []);
	const resetCallback = useCallback(() => {
		setCurrentResults([]);
	}, []);

	return (
		<div className={styles.search}>
			<SearchBar search={searchCallback} reset={resetCallback}/>
			{currentResults.length > 0 && <SearchResults list={currentResults}/>}
		</div>
	);
}

export default React.memo(SearchPanel);
