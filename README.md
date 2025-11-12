根据https://github.com/coffeehat/BIT-srun-login-script 进行修改
由于登陆页面的格式、登陆地址、api地址都不一样，所以专门写了一个适用于兰州大学校园网自动登录的脚本.

有人可能不知道这脚本有什么用，“手机设置里自动登录一下”也能做到, 为什么还需要这个脚本?
这个脚本初衷是用在无UI、没有浏览器的系统上, 比如刷有openwrt、iStoreOS等其他特殊系统的路由器, 这样就可以在没有办宽带、没有网线情况下, 让路由器连接iLZU无线网, 再进行数据包转发, 实现一个账号-多个设备连接, 再形成一个局域网.

always_online.py是防止自动掉线的脚本, 会每隔一段时间检测是否还能连上网, 不能的话就重新登录(记得运行时候后台运行, 忽略挂起信号, 命令示例(Linux): nohup python always_online.py > /dev/null 2>&1 &)
demo.py是登录一次, 也就是运行一次登录一次, 掉线了不重连, 命令示例(Linux): python always_online.py
