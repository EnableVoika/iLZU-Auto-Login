from BitSrunLogin.LoginManager import LoginManager

# 注意这里账号, 如果是校园生活(走流量)的话, 直接写账号就行
# 如果是学生办公(没有流量统计)的话, 账号需要写成  账号@study
# 例如 123456@study
lm = LoginManager()
lm.login(
    username = "Your account",
    password = "Your password"
)
