from fastapi.testclient import TestClient
from app.main import app
from uuid import uuid4
from datetime import date,timedelta

def test_workflow():
 c=TestClient(app); base='/api/v1'; assert c.get('/health').json()['status']=='ok'; res=c.get(base+'/properties?city=Hyderabad&limit=100').json(); assert res['total']==4; assert all(p['city']=='Hyderabad' for p in res['items']);p=res['items'][0]; pid=p['id']; email=uuid4().hex+'@example.test'; cred={'email':email,'password':'test-password-123'}; r=c.post(base+'/auth/register',json={**cred,'name':'Demo User'});assert r.status_code==201,r.text;h={'Authorization':'Bearer '+r.json()['access_token']};assert c.post(base+'/auth/login',json=cred).status_code==200;assert c.get(base+'/auth/me',headers=h).json()['email']==email;assert c.post(base+'/wishlist/'+pid,headers=h).json()==[pid];assert c.delete(base+'/wishlist/'+pid,headers=h).json()==[]; assert c.get(base+'/bookings').status_code==401
 body={'property_id':pid,'name':'Demo User','email':email,'date':(date.today()+timedelta(days=1)).isoformat(),'time':'10:00'};r=c.post(base+'/bookings',json=body,headers=h);assert r.status_code==201,r.text;assert c.post(base+'/bookings',json=body,headers=h).status_code==409;assert c.patch(base+'/bookings/'+r.json()['id']+'/cancel',headers=h).json()['status']=='cancelled';r=c.post(base+'/ai/chat',json={'message':'villa under 2 crore'}).json();assert r['mode']=='offline-rules';assert r['properties'];assert all(p['type']=='Villa' and p['price']<=2e7 for p in r['properties']);assert c.get(base+'/properties/unknown').status_code==404
