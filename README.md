# Seoul Bike Sharing Analysis

Du an phan tich nhu cau thue xe dap Seoul, ket hop du lieu thoi tiet va chat luong khong khi.

## Cau truc
- `data/raw/`: du lieu goc, khong sua truc tiep
- `data/interim/`: du lieu trung gian
- `data/processed/`: du lieu da xu ly
- `notebooks/`: thu thap, lam sach, EDA, ghep du lieu
- `src/`: ma nguon tai va xu ly du lieu
- `reports/figures/`: bieu do xuat ra

## Cai dat
```bash
conda env create -f environment.yml
conda activate seoul-bike
python -m src.download_data
```

## Du lieu
1. Seoul Bike Sharing Demand (UCI, 8,760 dong x 14 cot):
   https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand
   DOI: 10.24432/C5F62R (CC BY 4.0).
2. Seoul air quality hourly data:
   https://data.seoul.go.kr/dataList/OA-2218/S/1/datasetView.do
   Tai `일별평균대기오염도_2018.csv` va `일별평균대기오염도_2017.xlsx` tu muc file download, sau do dat vao `data/raw/`.
   Du lieu nay co trung binh theo gio va cac chat o nhiem, bao gom PM2.5. Chi giu cac dong trong khoang 2017-12-01 den 2018-11-30 khi ghep voi bike data.

## Quy trinh lam viec
```bash
git switch -c feature/<ten>-setup
git add README.md environment.yml .gitignore src notebooks
git commit -m "chore: initialize project structure"
git push -u origin feature/<ten>-setup
```
Sau do tao Pull Request tren GitHub. Khong chay `git push origin main`.

## Quy uoc commit
- `chore:` cau hinh / ha tang
- `data:` thu thap / mo ta du lieu (khong commit raw data)
- `feat:` them chuc nang
- `fix:` sua loi
- `docs:` tai lieu
- `eda:` phan tich kham pha

## Tai lieu tham khao
- UCI Seoul Bike Sharing Demand: https://doi.org/10.24432/C5F62R
- Seoul Open Data Plaza, Seoul air pollution hourly measurements: https://data.seoul.go.kr/dataList/OA-15526/A/1/datasetView.do
