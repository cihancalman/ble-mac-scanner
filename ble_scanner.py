import asyncio
import sys
import argparse
from bleak import BleakScanner

async def run_bulk_scan(mac_list_str, timeout):
    
    targets = [m.strip().replace(":", "").upper() for m in mac_list_str.split(",") if m.strip()]
    
    if not targets:
        print("ERROR: No target MACs provided")
        return

    
    devices = await BleakScanner.discover(timeout=timeout)
    
    found_any = False
    for d in devices:
       
        clean_found_mac = d.address.replace(":", "").upper()
        
        
        if clean_found_mac in targets:
            print(f"FOUND:{clean_found_mac}")
            found_any = True
            
    if not found_any:
        print("NONE_FOUND")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("macs", help="Comma separated MAC addresses")
    parser.add_argument("--timeout", type=float, default=10.0, help="Scan duration")
    args = parser.parse_args()

    try:
        asyncio.run(run_bulk_scan(args.macs, args.timeout))
    except Exception as e:
        print(f"ERROR:{str(e)}")
        sys.exit(1)