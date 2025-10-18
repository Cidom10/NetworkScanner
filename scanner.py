#!/user/bin/env python3

"""
Main file to handle CLI and output for the scanner

Command Line Usage:
- "--method" [tcp, ping, udp] 
- "--targets" [ip range]
- "--ports" [Specified ports to scan, separated by commas]

This version probes one IP at a time.
Future versions will implement threads/concurrency options
"""


