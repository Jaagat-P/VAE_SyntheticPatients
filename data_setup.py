import os
import pandas as pd
import pyreadstat
from pathlib import Path

def load_xpt_file(filepath):
    # The objective here is to load all of the relevant NHANES XPT data from online (pandas dataframe). 
    try:
        # Try to load data using pyreadstat first
        df, meta = pyreadstat.read_xport(filepath)
        return df
    except Exception as e1: 
        try:
            # exception for loading data using default encoding (still with pyreadstat)
            df, meta = pyreadstat.read_xport(filepath, encoding='latin1')
            return df
        except Exception as e2:
            try:
                df, meta = pyreadstat.read_xport(filepath, encoding='cp1252')
                return df
            except Exception as e3:
                # Try out pandas.read_sas
                try:
                    df = pd.read_sas(filepath, format='xport', encoding='latin1')
                    return df
                except Exception as e4:
                    return None # Can't load data using any of the methods tried, so we return None! 

def load_local_nhanes_data():
    
    print("Currently loading local NHANES data files from nhanes_data/...")
    
    data_files = {
        # Demographics
        'demographics': 'nhanes_data/DEMO_L.xpt',
        # Body Measures
        'body_measures': 'nhanes_data/BMX_L.xpt',
        # Blood Pressure
        'blood_pressure_exam': 'nhanes_data/BPXO_L.xpt',
        'blood_pressure_questionnaire': 'nhanes_data/BPQ_L.xpt',
        # Laboratory Results/Biomarkers, etc. 
        'cbc': 'nhanes_data/CBC_L.xpt',
        'glucose': 'nhanes_data/GLU_L.xpt',
        'hdl_cholesterol': 'nhanes_data/HDL_L.xpt',
        'total_cholesterol': 'nhanes_data/TCHOL_L.xpt',
        'triglycerides': 'nhanes_data/TRIGLY_L.xpt',
        'insulin': 'nhanes_data/INS_L.xpt',
        'ghb': 'nhanes_data/GHB_L.xpt',
        'hscrp': 'nhanes_data/HSCRP_L.xpt',
        'albumin_creatinine': 'nhanes_data/ALB_CR_L.xpt',
        # Laboratory - Other Results/Biomarkers, etc.
        'folate': 'nhanes_data/FOLATE_L.xpt',
        'fertin': 'nhanes_data/FERTIN_L.xpt',
        'lux': 'nhanes_data/LUX_L.xpt',
        'ihgem': 'nhanes_data/IHGEM_L.xpt',
        'fastq': 'nhanes_data/FASTQX_L.xpt',
        'pbcd': 'nhanes_data/PBCD_L.xpt',
        'vid': 'nhanes_data/VID_L.xpt',
        'tfr': 'nhanes_data/TFR_L.xpt',
        # Dietary info
        'dietary_recall': 'nhanes_data/DR1IFF_L.xpt',
        # Questionnaire data (e.g., medical history, smoking, alcohol usage, etc.)
        'medical_conditions': 'nhanes_data/MCQ_L.xpt',
        'alcohol_use': 'nhanes_data/ALQ_L.xpt',
        'smoking': 'nhanes_data/SMQ_L.xpt',
        'smoking_family': 'nhanes_data/SMQFAM_L.xpt',
        'smoking_recent': 'nhanes_data/SMQRTU_L.xpt',
        'physical_activity': 'nhanes_data/PAQ_L.xpt',
        'physical_activity_year': 'nhanes_data/PAQY_L.xpt',
        'depression': 'nhanes_data/DPQ_L.xpt',
        'diabetes': 'nhanes_data/DIQ_L.xpt',
        'kidney_questionnaire': 'nhanes_data/KIQ_U_L.xpt',
        'immunization': 'nhanes_data/IMQ_L.xpt',
        'hepatitis_a': 'nhanes_data/HEPA_L.xpt',
        'hepatitis_b': 'nhanes_data/HEPB_S_L.xpt',
        'hearing': 'nhanes_data/HEQ_L.xpt',
        # Try this; obtain relevant data from NHANES. If not present, skip. 
        'vision': 'nhanes_data/VIQ_L.xpt' if os.path.exists('nhanes_data/VIQ_L.xpt') else None,
        'oral_health': 'nhanes_data/OHQ_L.xpt',
        'occupational': 'nhanes_data/OCQ_L.xpt',
        'reproductive_health': 'nhanes_data/RHQ_L.xpt',
        'housing': 'nhanes_data/HUQ_L.xpt',
        'insurance': 'nhanes_data/HIQ_L.xpt',
        'mental_health': 'nhanes_data/HSQ_L.xpt',
        'drug_use': 'nhanes_data/DUQ_L.xpt' if os.path.exists('nhanes_data/DUQ_L.xpt') else None,
        # Additional files (add more as needed)
        # Functioning questionnaire
        'fnq': 'nhanes_data/FNQ_L.xpt' if os.path.exists('nhanes_data/FNQ_L.xpt') else None,
        # Diet behavior and nutrition questionnaire
        'dbq': 'nhanes_data/DBQ_L.xpt' if os.path.exists('nhanes_data/DBQ_L.xpt') else None,
        # Deramatology questionnaire 
        'deq': 'nhanes_data/DEQ_L.xpt' if os.path.exists('nhanes_data/DEQ_L.xpt') else None,
        # Early childhood questionnaire
        'ecq': 'nhanes_data/ECQ_L.xpt' if os.path.exists('nhanes_data/ECQ_L.xpt') else None,
        # Balance Questionnaire, etc. 
        'bpaq': 'nhanes_data/BAQ_L.xpt' if os.path.exists('nhanes_data/BAQ_L.xpt') else None,
        'acq': 'nhanes_data/ACQ_L.xpt' if os.path.exists('nhanes_data/ACQ_L.xpt') else None,
        'auq': 'nhanes_data/AUQ_L.xpt' if os.path.exists('nhanes_data/AUQ_L.xpt') else None,
        'slq': 'nhanes_data/SLQ_L.xpt' if os.path.exists('nhanes_data/SLQ_L.xpt') else None,
        'whq': 'nhanes_data/WHQ_L.xpt' if os.path.exists('nhanes_data/WHQ_L.xpt') else None,
        'rxqasa': 'nhanes_data/RXQASA_L.xpt' if os.path.exists('nhanes_data/RXQASA_L.xpt') else None,
        'rxq_rx': 'nhanes_data/RXQ_RX_L.xpt' if os.path.exists('nhanes_data/RXQ_RX_L.xpt') else None,
        'puqmec': 'nhanes_data/PUQMEC_L.xpt' if os.path.exists('nhanes_data/PUQMEC_L.xpt') else None,
        'uqpreg': 'nhanes_data/UCPREG_L.xpt' if os.path.exists('nhanes_data/UCPREG_L.xpt') else None,
        'tst': 'nhanes_data/TST_L.xpt' if os.path.exists('nhanes_data/TST_L.xpt') else None,
    }
    
    datasets = {}
    
    for category, filepath in data_files.items():
        if filepath and os.path.exists(filepath):
            try:
                df = load_xpt_file(filepath)
                if df is not None:
                    datasets[category] = df
            except Exception as e:
                print(f" Error processing {category}: {e}")
        elif filepath:
            print(f" Did not find file: {filepath}. Please make sure its downloaded and in the 'nhanes_data/' folder.")
    
    print(f"Success!")
    return datasets

if __name__ == "__main__":
    # Ensure the nhanes_data directory exists for testing
    Path("nhanes_data").mkdir(exist_ok=True)
    loaded_datasets = load_local_nhanes_data()
