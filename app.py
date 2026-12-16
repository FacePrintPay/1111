from fastapi import FastAPI
app=FastAPI(title='1111')
@app.get('/api/health')
def h(): return {'status':'ok','node':'1111'}
