"""Anton OS, Python 3. Run interactively. Secrets never leave process memory."""
import json, sys, time, urllib.request, urllib.error
ROOT = 'https://31-57-27-16.sslip.io'
class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args,**kwargs):
        return None
def post(path,data,token=None):
    headers={'Content-Type':'application/json'}
    if token:headers['Authorization']='Bearer '+token
    req=urllib.request.Request(ROOT+path,json.dumps(data).encode(),headers)
    with urllib.request.build_opener(Direct()).open(req,timeout=45) as response:
        return json.load(response)
def main():
    label='Python-'+__import__('secrets').token_hex(3)
    d=post('/device/'+label,{})
    print('Подтверди вход '+label+' на http://10.173.49.1:17842/ через свой VPN. Код на 5 минут:', d['user_code'],flush=True)
    for _ in range(75):
        time.sleep(4)
        result=post('/poll',{'device_code':d['device_code']})
        if 'access_token' in result:break
    else:return
    print('Готово. Введи evening, context, start или JSON. Выход — exit.',flush=True)
    for line in sys.stdin:
        s=line.strip()
        if s=='exit':break
        try:
            query=json.loads(s) if s.startswith('{') else {'op':s}
            print(json.dumps(post('/api',query,result['access_token']),ensure_ascii=False),flush=True)
        except ValueError:
            print('Проверь JSON',flush=True)
if __name__=='__main__':
    try:main()
    except urllib.error.HTTPError as error:print('HTTP',error.code,'Проверь доступ и статус последней операции.')
    except (OSError,ValueError):print('Ошибка подключения. Проверь последнюю операцию перед повтором.')
