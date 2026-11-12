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
   https://data.seoul.go.kr/dataList/OA-15526/A/1/datasetView.do
   Tai `AIR_HOUR_2017.csv` va `AIR_HOUR_2018.csv` tu muc file download, sau do dat vao `data/raw/`.
   Du lieu nay co trung binh theo gio va cac chat o nhiem, bao gom PM2.5. Chi giu cac dong trong khoang 2017-12-01 den 2018-11-30 khi ghep voi bike data.

**Khong commit file raw/processed lon len Git.** Dung Git LFS hoac kho luu tru du lieu rieng neu nhom can chia se file.

## Quy tac Git bat buoc
- Cam push truc tiep len `main`.
- Moi thanh vien lam tren branch ca nhan: `feature/<ten>-<cong-viec>`.
- Push branch len remote, tao Pull Request vao `main`.
- Chi merge sau khi nhom review va chap thuan.
- Bat buoc bat branch protection cho `main`, bat PR review va chan force-push.
- Khong commit data, ket qua phan tich, notebook output lon.
- Moi thanh vien tu commit tren branch minh; khong tao commit thay nguoi khac de can bang so luong.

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
