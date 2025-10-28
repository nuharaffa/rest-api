# 1. Import package FastAPI (class)
from fastapi import FastAPI, HTTPException
import pandas as pd
# 2. Create FastAPI object --> app (nama variable)
app = FastAPI()
# 3. Create some endpoints (GET)
# 3.1. endpoint main (untuk handle request yg masuk)
@app.get('/')
def handleMain():
    return {
        'msg': 'hello world'
    }
# 3.2. endpoint get all data
@app.get('/data')
def handleMain():
    # function handle untuk menampilkan data .csv
    # 1. read csv
    df = pd.read_csv('bikeshare_trips.csv').dropna()

    # 2. kasih dataframe, dataframe convert ke dictionary(JSON) dulu
    return df.to_dict(orient='records')

# 3.3. endpoint get specific data (url dinamis)
@app.get('/data/{trip_id}')
def handleMain(trip_id: int):
    # Menampilkan data dari csv berdasarkan trip_id yg diinginkan

    # 1. read .csv (tiap end point harus dibaca dulu datanya)
    df = pd.read_csv('bikeshare_trips.csv').dropna()

    # 2. Filtering 
    # karena data yang mau di return harus berupa hasil filter
    result = df[df.trip_id == trip_id]

    # 3. Cek apakah datanya kosong?
    if len(result) == 0:
        #Jika kosong, maka kasih error, kalau error gabisa pakai return
        # data error pakainya raise, detail (pesan erro yang ditampilkan)
        raise HTTPException(status_code=404, detail='Waduh, datanya gaada bro!')

    # 3. Hasil
    return result.to_dict(orient='records')