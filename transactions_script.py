import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)
logger.info('Iniciando job - Prueba técnica WOMPI')

def map_month(month_num):
    month_name = {
        '1': 'Enero',
        '2': 'Febrero',
        '3': 'Marzo',
        '4': 'Abril',
        '5': 'Mayo',
        '6': 'Junio',
        '7': 'Julio',
        '8': 'Agosto',
        '9': 'Septiembre',
        '10': 'Octubre',
        '11': 'Noviembre',
        '12': 'Diciembre'
    }

    return month_name[str(month_num)]

def load_transactions():
    
    return pd.read_json('transactions_50k.jsonl', lines=True)

def process_transactions(df):

    df = df.drop_duplicates(subset=['id'], keep='first', inplace=False, ignore_index=False)
    logger.info('Se limpiaron duplicados de las transacciones')

    normalized = pd.json_normalize(df['payment_method_type'], sep='_')
    normalized.index = df.index

    normalized = normalized.add_prefix('payment_method_type_')

    df = df.drop(columns=['payment_method_type']).join(normalized)
    logger.info('Se normalizó la columna payment_method_type')
    
    return df

def generate_view(df):

    df['created_at'] = pd.to_datetime(df['created_at'])

    df['Dia'] = df['created_at'].dt.date
    df['Mes'] = df['created_at'].dt.month.map(map_month)
    df['Año'] = df['created_at'].dt.year

    trxs_approved = df[df['status'].str.lower() == 'approved']
    logger.info(f'Filtro aplicado - transacciones aprobadas: {len(trxs_approved)}')

    return (
        trxs_approved
        .groupby(['Dia', 'Mes', 'Año', 'payment_method_type_extra_bin'])
        .agg(
            Cantidad_trxs_aprobadas=('id', 'count'),
            Monto_total_aprobado=('amount_in_cents', 'sum'),
        )
        .reset_index()
        .rename(columns={'payment_method_type_extra_bin': 'BIN'})
    )
    
def export_view(df):
    
    df.to_parquet('transactions_view.parquet', engine='pyarrow', index=False)

def main():

    try:

        trxs = load_transactions()
        logger.info(f'Se cargaron {len(trxs)} transacciones correctamente')

    except Exception as e:

        logger.exception('Error en el proceso')
        raise

    try:

        trxs_processed = process_transactions(trxs)

        view = generate_view(trxs_processed)
        logger.info('Vista generada')

        export_view(view)
        logger.info(f'Vista exportada')

    except Exception as e:

        logger.exception('Error en el proceso')
        raise 


if __name__ == "__main__":
    main()

