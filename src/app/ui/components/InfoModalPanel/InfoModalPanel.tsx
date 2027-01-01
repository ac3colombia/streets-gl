import React from "react";
import styles from './InfoModalPanel.scss';
import ModalPanel from "~/app/ui/components/ModalPanel";
import {IoLogoDiscord, IoLogoGithub} from "react-icons/io5";
import ModalCategoryContainer from "~/app/ui/components/ModalPanel/ModalCategoryContainer";
import ModalCategory from "~/app/ui/components/ModalPanel/ModalCategory";
import ModalPar from "~/app/ui/components/ModalPanel/ModalPar";
import ModalParAnchor from "~/app/ui/components/ModalPanel/ModalParAnchor";
import ModalButton from "~/app/ui/components/ModalButton";

const RepositoryURL = 'https://github.com/StrandedKitty/streets-gl';
const DiscordURL = 'https://discord.gg/bewggJ3eMC';

const Key: React.FC<{text: string}> = ({text}) => {
	return <kbd className={styles.keyboardKey}>{text}</kbd>;
};

const KeysConfig: {keys: JSX.Element; desc: string}[] = [
	{
		keys: <><Key text='W'/> <Key text='A'/> <Key text='S'/> <Key text='D'/> (+ <Key text='Shift'/> ) o botón izquierdo del mouse</>,
		desc: 'Mover la cámara'
	}, {
		keys: <><Key text='Q'/> <Key text='E'/> <Key text='R'/> <Key text='F'/> o botón derecho del mouse</>,
		desc: 'Inclinar y girar la cámara'
	}, {
		keys: <>Botón central del mouse</>,
		desc: 'Acercar la cámara al doble (2x)'
	}, {
		keys: <Key text='Tab'/>,
		desc: 'Cambiar entre cámara a ras de suelo (predeterminada) y cámara libre'
	}, {
		keys: <><Key text='Ctrl'/> + <Key text='P'/></>,
		desc: 'Borrar todas las teselas cargadas'
	}, {
		keys: <><Key text='Ctrl'/> + <Key text='U'/></>,
		desc: 'Mostrar u ocultar la interfaz'
	}, {
		keys: <><Key text='Ctrl'/> + <Key text='B'/></>,
		desc: 'Pausar el tráfico aéreo'
	}
];

const InfoModalPanel: React.FC<{
	onClose: () => void;
}> = (
	{
		onClose
	}
) => {
	return <ModalPanel title={'Información'} onClose={onClose}>
		<ModalCategoryContainer>
			<ModalCategory>
				<ModalPar isSmall={true}>
					Streets GL v{VERSION}
					{' '}
					<ModalParAnchor
						href={`https://github.com/StrandedKitty/streets-gl/commit/${COMMIT_SHA}`}
					>
						{COMMIT_SHA.slice(0, 7)}
					</ModalParAnchor>
					{' '}
					{COMMIT_BRANCH}
				</ModalPar>
				<ModalPar>
					<div className={styles.links}>
						<a
							className={styles.anchor}
							href={RepositoryURL}
							target={'_blank'}
						>
							<ModalButton
								text={'Repositorio en GitHub'}
								icon={<IoLogoGithub size={16}/>}
							/>
						</a>
						<a
							className={styles.anchor}
							href={DiscordURL}
							target={'_blank'}
						>
							<ModalButton
								text={'Servidor de Discord'}
								icon={<IoLogoDiscord size={16}/>}
							/>
						</a>
					</div>
				</ModalPar>
			</ModalCategory>
		</ModalCategoryContainer>
		<ModalCategoryContainer>
			<ModalCategory label={'Datos y licencias'}>
				<ModalPar isSmall={true}>Mapa: © <ModalParAnchor href={'https://www.openstreetmap.org/copyright'}>colaboradores de OpenStreetMap</ModalParAnchor> (ODbL).</ModalPar>
				<ModalPar isSmall={true}>Relieve (AC3, a partir de <ModalParAnchor href={'https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM'}>Copernicus DEM GLO-30</ModalParAnchor>): produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved. The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30.</ModalPar>
				<ModalPar isSmall={true}>Letra Inter © The Inter Project Authors (SIL Open Font License 1.1).</ModalPar>
			</ModalCategory>
		</ModalCategoryContainer>
		<ModalCategoryContainer>
			<ModalCategory label={'Controles de teclado y mouse'}>
				<div className={styles.controls}>
					{
						KeysConfig.map(({keys, desc}, i) => (
							<div className={styles.controlsRow} key={i}>
								<div className={styles.controlsRow__desc}>{desc}</div>
								<div className={styles.controlsRow__keys}>{keys}</div>
							</div>
						))
					}
				</div>
			</ModalCategory>
		</ModalCategoryContainer>
	</ModalPanel>;
}

export default React.memo(InfoModalPanel);