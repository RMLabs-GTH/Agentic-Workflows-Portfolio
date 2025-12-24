#!/bin/bash
cd "$(dirname "$0")/Lead_Enrichment_MVP"
/usr/bin/python3 enrich.py
read -p "Press enter to close..."
