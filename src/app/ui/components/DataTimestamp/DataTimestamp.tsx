import React, {useContext} from "react";
import {useRecoilValue} from "recoil";
import styles from './DataTimestamp.scss';
import {AtomsContext} from "~/app/ui/UI";

const DataTimestamp: React.FC = () => {
	const atoms = useContext(AtomsContext);
	const date = useRecoilValue(atoms.dataTimestamp);

	return (
		<div className={styles.timestamp}>
			Datos del {date ? date.toLocaleDateString('es-CO') : '???'} a las {date ? date.toLocaleTimeString('es-CO') : '???'}
		</div>
	);
};

export default React.memo(DataTimestamp);
