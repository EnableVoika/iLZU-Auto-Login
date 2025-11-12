import os
import time
from BitSrunLogin.LoginManager import LoginManager

def is_connect_internet(testip):
    status = os.system(u"ping {} -c 8".format(testip))
    return status == 0

def always_login(username, password, testip, checkinterval):
    lm = LoginManager()
    login = lambda : lm.login(username=username, password=password)
    timestamp = lambda : print(time.asctime(time.localtime(time.time())))

    timestamp()
    try:
        login()
    except Exception:
        pass
    while 1:
        time.sleep(checkinterval) 
        if not is_connect_internet(testip):
            timestamp()
            try:
                login()
            except Exception:
                pass

# 注意这里账号, 如果是校园生活(走流量)的话, 直接写账号就行
# 如果是学生办公(没有流量统计)的话, 账号需要写成  账号@study
# 例如 123456@study 
if __name__ == "__main__":
    
    # 你需要修改的地方 -- Your account info here 开始
    username = "Your account"
    password = "Your password"
    # 你需要修改的地方 -- Your account info here 结束

    # 不要改这里, 这是用来检测当前网络是否畅通的IP地址
    # IP to test whether the Internet is connected
    testip = "114.114.114.114"
    checkinterval = 5 * 60

    always_login(username, password, testip, checkinterval)
