#!/bin/bash
# ============================================================
# Job 2: PFAZ 2+3 -- AI Egitimi + ANFIS Egitimi
# PFAZ 1 tamamlandiktan SONRA calistir.
# Calistirma: sbatch truba/slurm_jobs/job2_pfaz02_03.sh
# Beklenen sure: 8-15 saat
# ============================================================
#SBATCH -p orfoz
#SBATCH -A ahmacar
#SBATCH -J nucphys-pfaz0203
#SBATCH -N 1
#SBATCH -n 1
#SBATCH -c 112
#SBATCH -C weka
#SBATCH --time=1-00:00:00
#SBATCH --output=/arf/scratch/ahmacar/hpcv1_outputs_nucv2/logs/job2_pfaz0203_%j.out
#SBATCH --error=/arf/scratch/ahmacar/hpcv1_outputs_nucv2/logs/job2_pfaz0203_%j.err
#SBATCH --chdir=/arf/scratch/ahmacar/hpcv1_outputs_nucv2
#SBATCH --mail-type=BEGIN,END,FAIL
#SBATCH --mail-user=ahmetkemalacar@gmail.com

echo "===================================================="
echo " Job 2: PFAZ 2+3 -- AI + ANFIS Egitimi"
echo " Job ID    : $SLURM_JOB_ID"
echo " Node      : $SLURMD_NODENAME"
echo " Baslangic : $(date)"
echo "===================================================="

module purge
module load apps/truba-ai/cpu-2024.0
echo "[OK] Python: $(python3 --version)"

export OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1
export CUDA_VISIBLE_DEVICES=""
export TF_CPP_MIN_LOG_LEVEL=3
export HPC_MODE=1
export _PFAZ_PARALLEL_ACTIVE=0

PROJECT_DIR="${PROJECT_DIR:-/arf/home/ahmacar/hpcv1}"  # BUG-89: env override
OUTPUT_DIR="${OUTPUT_DIR:-/arf/scratch/ahmacar/hpcv1_outputs_nucv2}"  # BUG-89: env override
mkdir -p "$OUTPUT_DIR/logs" "$OUTPUT_DIR/trained_models" "$OUTPUT_DIR/anfis_models"

cd "$PROJECT_DIR" || { echo "[HATA] $PROJECT_DIR bulunamadi!"; exit 1; }

# PFAZ 1 cikti kontrolu
if [ ! -d "$OUTPUT_DIR/generated_datasets" ] || [ -z "$(ls -A $OUTPUT_DIR/generated_datasets 2>/dev/null)" ]; then
    echo "[HATA] generated_datasets bos! PFAZ 1 tamamlandi mi?"
    exit 1
fi

echo "[START] PFAZ 2 basliyor -- $(date)"
python3 -u main.py --pfaz 2 2>&1 | tee "$OUTPUT_DIR/logs/pfaz02_${SLURM_JOB_ID}.log"
EXIT_PFAZ2=${PIPESTATUS[0]}  # BUG-85: $? would capture tee exit, not python exit
echo "[PFAZ2] Exit: $EXIT_PFAZ2 -- $(date)"

# BUG-91: PFAZ2 basarisizsa PFAZ3'u calistirma -- eksik AI modelleriyle ANFIS secimi anlamsiz
if [ "$EXIT_PFAZ2" -ne 0 ]; then
    echo "[HATA] PFAZ2 basarisiz (exit=$EXIT_PFAZ2). PFAZ3 atlaniyor."
    echo "[INFO] PFAZ2 loguna bakin: $OUTPUT_DIR/logs/pfaz02_${SLURM_JOB_ID}.log"
    exit "$EXIT_PFAZ2"
fi

echo "[START] PFAZ 3 basliyor -- $(date)"
python3 -u main.py --pfaz 3 2>&1 | tee "$OUTPUT_DIR/logs/pfaz03_${SLURM_JOB_ID}.log"
EXIT_PFAZ3=${PIPESTATUS[0]}  # BUG-85: $? would capture tee exit, not python exit
echo "[PFAZ3] Exit: $EXIT_PFAZ3 -- $(date)"

EXIT_CODE=$EXIT_PFAZ3

# Multiseed varyans calismasi (tez metodolojisi -- gercek std/CI95). Seceneek-A:
# Ana PFAZ2 tek-seed(42) trained_models/ uretti (PFAZ3-13 onu besler).
# Multiseed AYRI dizine yazar, downstream'i etkilemez.
echo "[START] PFAZ2 Multiseed varyans -- $(date)"
python3 -u -m pfaz_modules.pfaz02_ai_training.multiseed_pfaz2_runner \
    "$OUTPUT_DIR/multiseed" \
    --datasets-dir "$OUTPUT_DIR/generated_datasets" \
    --training-config-path pfaz_modules/pfaz02_ai_training/training_configs_20.json \
    2>&1 | tee "$OUTPUT_DIR/logs/pfaz02_multiseed_${SLURM_JOB_ID}.log"
EXIT_MULTISEED=${PIPESTATUS[0]}
echo "[Multiseed] Exit: $EXIT_MULTISEED -- $(date) (downstream'i etkilemez, bilgi amacli)"

echo "===================================================="
echo " Job 2 tamamlandi: $(date)"
echo " PFAZ2: $EXIT_PFAZ2 | PFAZ3: $EXIT_PFAZ3 | Multiseed: $EXIT_MULTISEED"
echo "===================================================="
exit $EXIT_CODE
