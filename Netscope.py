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
    a.add_parser('ping_domen', help='just ping_domen')
    a.add_parser('ping_ip', help='just ping_ip')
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
        ping_domen.domping()
    elif args.a == "ping_ip":
        ping_ip.ipping()

if __name__ == "__main__":
    main()
