import argparse
from ut import ip4, ip6, localip, mac, ping_domen, ping_ip


def main():
    parser = argparse.ArgumentParser(prog="Netscope",description="Netscope")
    a = parser.add_subparsers(dest="a",required=True)
    a.add_parser('mac',help='just mac')
    a.add_parser('localip', help='just localip')

    a.add_parser('ip4', help='just ip4')
    a.add_parser('ip6', help='just ip6')
    z_ip = a.add_parser('ping_domen', help='just ping_domen')
    x_ip = a.add_parser('ping_ip', help='just ping_ip ')
    x_ip.add_argument("-a", dest="ip",help='write your ip',default="1.1.1.1")
    x_ip.add_argument("-c",dest="count",default=3,type=int,help='write count')
    x_ip.add_argument("-s",action="store_true",dest="short",help="answer be short")
    z_ip.add_argument("-a", dest="domen",help='write your domen',default="google.com")
    z_ip.add_argument("-c", dest="count", default=3, type=int,help='write your count')
    z_ip.add_argument("-s", action="store_true", dest="short", help="answer be short")
    args = parser.parse_args()
    if args.a == 'mac':
        mac.checkmac()
    elif args.a == 'ip4':
        ip4.ip_4()
    elif args.a == 'ip6':
        ip6.ip_6()
    elif args.a == 'localip':
        localip.locip()
    elif args.a == 'ping_domen':
        ping_domen.domping(args.domen, args.count,args.short)
    elif args.a == "ping_ip":
        ping_ip.ipping(args.ip, args.count,args.short)

if __name__ == "__main__":
    main()