# gns3-ssh-key-generator

A simple script that auto-generates SSH (RSA) on every Cisco IOU node in a GNS3 lab, so each device is ready for SSH access.

For lab use only.

## Usage
```
python main.py
```

## Notes
- Run it against a lab project only.
- Console access in GNS3 is unencrypted, which is acceptable on a local lab and not on a real network.
- Key generation takes longer on larger key sizes, so allow time per node.
- No passwords or keys are saved by the script.

## Known limitations
- Only Cisco IOU nodes are handled.

