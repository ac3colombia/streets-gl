import React from "react";
import Panel from "~/app/ui/components/Panel";
import styles from './LegalAttributionPanel.scss';

const LegalAttribution: React.FC = () => {
	return <Panel className={styles.attributionPanel}>
		© <a href={'https://www.openstreetmap.org/copyright'} target={'_blank'}>colaboradores de OpenStreetMap</a>
		{' '}
		© <span>Powered by Esri</span>
		{' · '}
		<a href={'https://github.com/StrandedKitty/streets-gl'} target={'_blank'}>Streets GL</a> · <a href={'https://www.ac3.org.co/'} target={'_blank'}>AC3</a>
	</Panel>
}

export default React.memo(LegalAttribution);