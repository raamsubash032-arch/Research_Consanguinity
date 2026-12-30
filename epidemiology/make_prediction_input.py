"""Pack the three CSV files from step 7 into the ZIP that ../prediction reads.

Usage (from this folder, after run_pipeline.sh):
    python make_prediction_input.py export_v3 NFHS_SouthIndia_consanguinity_datasets_v3.zip

The prediction code checks the SHA-256 of each CSV file inside the ZIP, so the ZIP
itself does not need to match the original byte for byte. Keep the ZIP out of Git:
it contains individual survey records.
"""
import sys
import zipfile
from pathlib import Path

FILES = ['women_ever_married.csv', 'pregnancies_last5y.csv', 'births.csv']

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
with zipfile.ZipFile(dst, 'x', compression=zipfile.ZIP_DEFLATED) as z:
    for name in FILES:
        z.write(src / name, arcname=name)
print('Wrote', dst)
