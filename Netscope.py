import argparse
import localip
import ip4
import  ip6
import mac
import ping_domen
import ping_ip
def main():
    parser = argparse.ArgumentParser(prog="Netscope",description="Netscope")
    a = parser.add_subparsers(dest="a",required=True)
    a.add_parser('mac',help='just mac')
    a.add_parser('localip', help='just localip')

    a.add_parser('ip4', help='just ip4')
    a.add_parser('ip6', help='just ip6')
    z_ip = a.add_parser('ping_domen', help='just ping_domen')
    x_ip = a.add_parser('ping_ip', help='just ping_ip ')
    x_ip.add_argument("-a", dest="ip", required=True,help='write your ip')
    x_ip.add_argument("-c",dest="count",default=3,type=int,help='write count')
    z_ip.add_argument("-a", dest="domen", required=True,help='write your domen')
    z_ip.add_argument("-c", dest="count", default=3, type=int,help='write your count')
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
        ping_domen.domping(args.domen,args.count)
    elif args.a == "ping_ip":
        ping_ip.ipping(args.ip,args.count)

if __name__ == "__main__":
    main()
