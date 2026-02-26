


## Compute Log — PR 4
==================================================

SYSTEM INFORMATION

==================================================

OS:         Windows 11

Version:    10.0.26100

Machine:    AMD64

Processor:  Intel64 Family 6 Model 140 Stepping 1, GenuineIntel

Python:     3.13.3 (tags/v3.13.3:6280bb5, Apr  8 2025, 14:47:33) \[MSC v.1943 64 bit (AMD64)]



Benchmark 1 — sum(range(5,000,000))

&nbsp; Result:  12,499,997,500,000

&nbsp; Time:    0.0687 seconds



Benchmark 2 — list comprehension (n=1,000,000)

&nbsp; First 5: \[0, 1, 4, 9, 16]

&nbsp; Time:    0.0657 seconds



Benchmark 3 — string join (n=100,000)

&nbsp; Length:  588,889 characters

&nbsp; Time:    0.0101 seconds



==================================================

SUMMARY

==================================================

&nbsp; sum benchmark:    0.0687s

&nbsp; list benchmark:   0.0657s

&nbsp; string benchmark: 0.0101s


## RAM

Total RAM: 8 GB