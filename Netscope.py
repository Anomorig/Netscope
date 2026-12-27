#!/usr/bin/env python3
import argparse
from ut import ip, localip, mac, ping, tcp


def main():
    parser = argparse.ArgumentParser(prog="Netscope",description="Netscope")
    a = parser.add_subparsers(dest="a",required=True)
    a.add_parser('mac',help='just mac')
    a.add_parser('localip', help='just localip')

    url = a.add_parser("req",help="just url")
    url.add_argument("-u",dest="url",help="write url",default="google.com")
    type_ip = a.add_parser('ip', help='just ip')
    x_ip = a.add_parser('ping', help='just ping')
    x_ip.add_argument("-a", dest="target",help='write your ip',default="1.1.1.1")
    x_ip.add_argument("-c",dest="count",default=3,type=int,help='write count')
    x_ip.add_argument("-s",action="store_true",dest="short",help="answer be short")
    type_ip.add_argument("-i",dest="typ",default=4,type=int,help="type ip",choices=[4,6])
    type_ip.add_argument("-s", dest="service", default=1, type=int, help="type service", choices=[1,2,3,4])

    args = parser.parse_args()
    if args.a == 'mac':
        mac.checkmac()
    elif args.a == 'ip':
        ip.ip(args.typ,args.service)
    elif args.a == "req":
        tcp.req(args.url)
    elif args.a == 'localip':
        localip.locip()
    elif args.a == "ping":
        ping.ipping(args.target, args.count, args.short)

if __name__ == "__main__":
    main()