# Traducción al español de la interfaz de streets.gl para 3d.ac3.org.co (AC3, 29-dic-2026).
# streets.gl no tiene sistema de idiomas: los textos están escritos en el código.
# Este script reemplaza SOLO cadenas exactas (con sus comillas o etiquetas alrededor, para no
# tocar identificadores). Es idempotente: si ya está traducido, lo dice y no hace nada.
# Uso (en ~/streetsgl_build, DESPUÉS de parche_ac3.py):  python3 traducir_es.py
# Al final imprime las cadenas que NO encontró: si sale una versión nueva de streets.gl,
# esa lista dice qué textos cambiaron o se movieron y hay que revisar a mano.
# Formato de cada entrada: (archivo, texto original exacto, texto en español[, "todas"])
#   "todas" = reemplazar todas las apariciones (p. ej. listas de opciones repetidas).
import os, sys

C = "src/app/Config.ts"
UI = "src/app/ui/components/"
TRAD = [
	# --- Configuración (etiquetas y opciones) ---
	(C, "label: 'Vertical field of view'", "label: 'Campo de visión vertical'"),
	(C, "label: 'Text labels'", "label: 'Etiquetas de texto'"),
	(C, "label: 'Use terrain elevation data'", "label: 'Relieve del terreno'"),
	(C, "label: 'Real-time air traffic'", "label: 'Tráfico aéreo en tiempo real'"),
	(C, "label: 'Shadows'", "label: 'Sombras'"),
	(C, "label: 'Depth of field'", "label: 'Profundidad de campo'"),
	(C, "label: 'Aperture'", "label: 'Apertura'"),
	(C, "label: 'Focusing mode'", "label: 'Modo de enfoque'"),
	(C, "label: 'Bloom'", "label: 'Resplandor (bloom)'"),
	(C, "label: 'Screen-space reflections'", "label: 'Reflejos (SSR)'"),
	(C, "label: 'Screen-space ambient occlusion'", "label: 'Oclusión ambiental (SSAO)'"),
	(C, "statusLabels: ['Disabled', 'Enabled']", "statusLabels: ['Desactivado', 'Activado']", "todas"),
	(C, "statusLabels: ['Disabled', 'Low', 'Medium', 'High']", "statusLabels: ['Desactivadas', 'Bajas', 'Medias', 'Altas']"),
	(C, "statusLabels: ['Disabled', 'Low quality', 'High quality']", "statusLabels: ['Desactivado', 'Calidad baja', 'Calidad alta']", "todas"),
	(C, "statusLabels: ['Screen center', 'Cursor position']", "statusLabels: ['Centro de la pantalla', 'Posición del cursor']"),
	# --- Ventana de información ---
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "<ModalPanel title={'Information'}", "<ModalPanel title={'Información'}"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "text={'GitHub repository'}", "text={'Repositorio en GitHub'}"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "text={'Discord server'}", "text={'Servidor de Discord'}"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "label={'Keyboard and mouse controls'}", "label={'Controles de teclado y mouse'}"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", " or left mouse\n\t\t\tbutton</>", " o botón izquierdo del mouse</>"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: 'Camera movement'", "desc: 'Mover la cámara'"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", " or right mouse button</>", " o botón derecho del mouse</>"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: 'Camera pitch and yaw'", "desc: 'Inclinar y girar la cámara'"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "<>Middle mouse button</>", "<>Botón central del mouse</>"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: '2x camera zoom'", "desc: 'Acercar la cámara al doble (2x)'"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: 'Toggle between ground camera mode (default) and free camera mode'", "desc: 'Cambiar entre cámara a ras de suelo (predeterminada) y cámara libre'"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: 'Purge all loaded tiles'", "desc: 'Borrar todas las teselas cargadas'"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: 'Toggle UI visibility'", "desc: 'Mostrar u ocultar la interfaz'"),
	(UI + "InfoModalPanel/InfoModalPanel.tsx", "desc: 'Pause air traffic'", "desc: 'Pausar el tráfico aéreo'"),
	# --- Ventana de configuración ---
	(UI + "SettingsModalPanel/SettingsModalPanel.tsx", "<ModalPanel title={'Settings'}", "<ModalPanel title={'Configuración'}"),
	(UI + "SettingsModalPanel/SettingsModalPanel.tsx", "label={'Graphics'}", "label={'Gráficos'}"),
	(UI + "SettingsModalPanel/SettingsModalPanel.tsx", "labels={['Reset to defaults']}", "labels={['Restablecer valores predeterminados']}"),
	(UI + "SettingsModalPanel/SettingsModalPanel.tsx", "label={'Overpass endpoints'}", "label={'Servidores Overpass'}"),
	(UI + "SettingsModalPanel/SettingsModalPanel.tsx", "labels={['Add endpoint', 'Reset to defaults']}", "labels={['Agregar servidor', 'Restablecer valores predeterminados']}"),
	(UI + "ModalPanel/Endpoint.tsx", "placeholder={'Enter URL starting with https://'}", "placeholder={'Escriba una dirección que empiece por https://'}"),
	(UI + "ModalPanel/Endpoint.tsx", "{isEnabled ? 'Turn off' : 'Turn on'}", "{isEnabled ? 'Desactivar' : 'Activar'}"),
	# --- Lugares guardados ---
	(UI + "SavedPlacesModalPanel/SavedPlacesModalPanel.tsx", "<ModalPanel title={'Saved places'}", "<ModalPanel title={'Lugares guardados'}"),
	(UI + "SavedPlacesModalPanel/SavedPlacesModalPanel.tsx", "data.display_name = 'Unknown location';", "data.display_name = 'Lugar desconocido';"),
	(UI + "SavedPlacesModalPanel/SavedPlacesModalPanel.tsx", "country: 'Earth'", "country: 'Tierra'"),
	(UI + "SavedPlacesModalPanel/SavedPlacesModalPanel.tsx", "\t\t\t\t\t\t\tNothing here yet\n", "\t\t\t\t\t\t\tTodavía no hay lugares guardados\n"),
	(UI + "SavedPlacesModalPanel/SavedPlacesModalPanel.tsx", "labels={['Save current position']}", "labels={['Guardar la posición actual']}"),
	(UI + "SavedPlacesModalPanel/SavedPlace.tsx", "\t\t\t\tGo\n\t\t\t</button>", "\t\t\t\tIr\n\t\t\t</button>"),
	# --- Buscador ---
	(UI + "SearchPanel/SearchBar.tsx", "placeholder={'Search any place'}", "placeholder={'Buscar un lugar'}"),
	# --- Hora del día ---
	(UI + "TimePanel/TimePanel.tsx", "const presets = ['Dynamic', 'Morning', 'Noon', 'Evening'];", "const presets = ['Dinámica', 'Mañana', 'Mediodía', 'Tarde'];"),
	(UI + "TimePanel/TimePanel.tsx", ">Time of day</div>", ">Hora del día</div>"),
	(UI + "TimePanel/TimeControls.tsx", "\t\t\tReset to current date and time\n", "\t\t\tVolver a la fecha y hora actuales\n"),
	# --- Panel del edificio seleccionado ---
	(UI + "SelectionPanel/SelectionPanel.tsx", "tags.name ?? 'Unnamed building'", "tags.name ?? 'Edificación sin nombre'"),
	(UI + "SelectionPanel/SelectionPanel.tsx", "activeFeature.type === 0 ? 'Way' : 'Relation';", "activeFeature.type === 0 ? 'Vía' : 'Relación';"),
	(UI + "SelectionPanel/SelectionPanel.tsx", "text={'Open on openstreetmap.org'}", "text={'Ver en openstreetmap.org'}"),
	(UI + "SelectionPanel/SelectionPanel.tsx", "text={'Edit in iD'}", "text={'Editar en iD'}"),
	# --- Tipos de edificación (etiqueta building=*) ---
	(UI + "SelectionPanel/buildingTypes.ts", "yes: 'Building',", "yes: 'Edificación',"),
	(UI + "SelectionPanel/buildingTypes.ts", "house: 'House',", "house: 'Casa',"),
	(UI + "SelectionPanel/buildingTypes.ts", "residential: 'Residential building',", "residential: 'Edificio residencial',"),
	(UI + "SelectionPanel/buildingTypes.ts", "detached: 'Detached house',", "detached: 'Casa independiente',"),
	(UI + "SelectionPanel/buildingTypes.ts", "garage: 'Garage',", "garage: 'Garaje',"),
	(UI + "SelectionPanel/buildingTypes.ts", "garages: 'Garages',", "garages: 'Garajes',"),
	(UI + "SelectionPanel/buildingTypes.ts", "apartments: 'Apartment building',", "apartments: 'Edificio de apartamentos',"),
	(UI + "SelectionPanel/buildingTypes.ts", "shed: 'Shed',", "shed: 'Cobertizo',"),
	(UI + "SelectionPanel/buildingTypes.ts", "hut: 'Hut',", "hut: 'Choza',"),
	(UI + "SelectionPanel/buildingTypes.ts", "industrial: 'Industrial building',", "industrial: 'Edificio industrial',"),
	(UI + "SelectionPanel/buildingTypes.ts", "farm_auxiliary: 'Farm building',", "farm_auxiliary: 'Construcción de finca',"),
	(UI + "SelectionPanel/buildingTypes.ts", "roof: 'Roof',", "roof: 'Techo',"),
	(UI + "SelectionPanel/buildingTypes.ts", "commercial: 'Commercial building',", "commercial: 'Edificio comercial',"),
	(UI + "SelectionPanel/buildingTypes.ts", "semidetached_house: 'Semidetached house',", "semidetached_house: 'Casa pareada',"),
	(UI + "SelectionPanel/buildingTypes.ts", "school: 'School',", "school: 'Colegio o escuela',"),
	(UI + "SelectionPanel/buildingTypes.ts", "retail: 'Retail building',", "retail: 'Local comercial',"),
	(UI + "SelectionPanel/buildingTypes.ts", "construction: 'A building under construction',", "construction: 'Edificación en construcción',"),
	(UI + "SelectionPanel/buildingTypes.ts", "church: 'Church',", "church: 'Iglesia',"),
	(UI + "SelectionPanel/buildingTypes.ts", "office: 'Office building',", "office: 'Edificio de oficinas',"),
	(UI + "SelectionPanel/buildingTypes.ts", "service: 'Service building',", "service: 'Edificio de servicios',"),
	(UI + "SelectionPanel/buildingTypes.ts", "barn: 'Barn',", "barn: 'Granero',"),
	(UI + "SelectionPanel/buildingTypes.ts", "cathedral: 'Cathedral',", "cathedral: 'Catedral',"),
	(UI + "SelectionPanel/buildingTypes.ts", "government: 'Government building',", "government: 'Edificio de gobierno',"),
	(UI + "SelectionPanel/buildingTypes.ts", "tower: 'Tower',", "tower: 'Torre',"),
	# --- Pantalla de carga, fecha de los datos y atribución ---
	(UI + "screens/LoadingScreen/LoadingScreen.tsx", "`Loading ${loadingPath}` : 'Done'", "`Cargando ${loadingPath}` : 'Listo'"),
	(UI + "screens/LoadingScreen/LoadingScreen.tsx", "\t\t\t\t\tReport an issue\n", "\t\t\t\t\tInformar un problema\n"),
	(UI + "DataTimestamp/DataTimestamp.tsx", "Data updated on {date ? date.toLocaleDateString() : '???'} at {date ? date.toLocaleTimeString() : '???'}",
	 "Datos del {date ? date.toLocaleDateString('es-CO') : '???'} a las {date ? date.toLocaleTimeString('es-CO') : '???'}"),
	(UI + "LegalAttributionPanel/LegalAttributionPanel.tsx", "target={'_blank'}>OpenStreetMap</a> contributors", "target={'_blank'}>colaboradores de OpenStreetMap</a>"),
	("src/index.html", '<meta name="description" content="Streets GL is a OpenStreetMap 3D renderer that allows to explore the whole world in great detail">',
	 '<meta name="description" content="Mapa 3D de Colombia con datos de OpenStreetMap, hecho con Streets GL por AC3, capítulo de OpenStreetMap en Colombia.">'),
]
# No se traducen a propósito: nombres propios (Streets GL, OpenStreetMap, Esri y «Powered by Esri»,
# que es su atribución exigida, iD, TAA, GitHub, Discord), teclas, 'General' (igual en español),
# 'Hospital' (igual), y las herramientas de depuración (DebugInfo, RenderGraphViewer).

def main():
	faltan = []; hechas = ya = 0
	cache = {}
	for e in TRAD:
		arch, orig, es = e[0], e[1], e[2]
		todas = len(e) > 3 and e[3] == "todas"
		if not os.path.exists(arch):
			faltan.append((arch, orig, "NO EXISTE EL ARCHIVO")); continue
		t = cache.setdefault(arch, open(arch, encoding="utf-8").read())
		n = t.count(orig)
		if n == 0:
			if es in t: ya += 1
			else: faltan.append((arch, orig, "no se encontró"))
			continue
		if n > 1 and not todas:
			faltan.append((arch, orig, "aparece %d veces; revisar a mano" % n)); continue
		cache[arch] = t.replace(orig, es); hechas += 1
	for arch, t in cache.items():
		with open(arch, "w", encoding="utf-8") as fh: fh.write(t)
	print("traducción: %d reemplazadas, %d ya estaban en español, %d SIN ENCONTRAR" % (hechas, ya, len(faltan)))
	for arch, orig, motivo in faltan:
		print("  [!] %s: %r (%s)" % (arch, orig, motivo))
	return 1 if faltan else 0

if __name__ == "__main__":
	sys.exit(main())
