#!/usr/bin/env python3
# 从 xray 配置里读出住宅代理（tag=resi）并输出 pproxy 远端地址
import json,sys
c=json.load(open('/etc/xray/config.json'))
for o in c.get('outbounds',[]):
    if o.get('tag')=='resi':
        s=o['settings']['servers'][0]; p=o.get('protocol','socks')
        u=(s.get('users') or [{}])[0]
        scheme='socks5' if p=='socks' else 'http'
        auth=f"#{u['user']}:{u['pass']}" if u.get('user') else ''
        print(f"{scheme}://{s['address']}:{s['port']}{auth}"); sys.exit(0)
sys.exit(1)
