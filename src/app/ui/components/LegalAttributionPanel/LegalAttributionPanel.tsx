import React from "react";
import Panel from "~/app/ui/components/Panel";
import styles from './LegalAttributionPanel.scss';

const LegalAttribution: React.FC = () => {
	return <Panel className={styles.attributionPanel}>
		© <a href={'https://www.openstreetmap.org/copyright'} target={'_blank'}>colaboradores de OpenStreetMap</a>
		{' '}
		<a href={'https://dataspace.copernicus.eu/explore-data/data-collections/copernicus-contributing-missions/collections-description/COP-DEM'} target={'_blank'} title={'produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved The organisations in charge of the Copernicus programme by law or by delegation do not incur any liability for any use of the Copernicus WorldDEM-30'}>Relieve: Copernicus WorldDEM-30 © DLR e.V., © Airbus</a>
		{' · '}
		<a href={'https://github.com/StrandedKitty/streets-gl'} target={'_blank'}>Streets GL</a> · <a href={'https://www.ac3.org.co/'} target={'_blank'}>AC3</a>
	</Panel>
}

export default React.memo(LegalAttribution);