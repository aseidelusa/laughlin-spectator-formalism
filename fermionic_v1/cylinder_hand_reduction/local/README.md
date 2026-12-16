# Local alternatives to the cylinder field comparison

[The five-page note](local.pdf) and [its source](local.tex) prove an obstruction to short orbital windows. This is a limitation of a proposed reduction. The all-circumference gap remains valid.

At x = 3/5 and x = 49/80, respectively, output diameter four and five fail even at zero gap for every positive parity ratio. The hypotheses include a common prescription for all particle numbers, stars, prices conditioned on nearby occupations, and a trimer test accompanied by an individual marker budget. Section 2 specifies two versions of the budget. One grants a joint quartet comparison giving any fraction from zero to one of the double contact for use in that budget. In that version input orbitals can be arbitrary. The result does not address delocalized emitted orbitals, larger windows, or the use of further coupled information across markers.

The two checks below need only standard Python 3 and the files in this directory. The first contains the data, reconstructs the physical rows and proves the star and scalar inequalities exactly. The second reads those data and reuses the row reconstruction. It checks ranks and exchange directly in Slater coordinates, tests the full star matrices without reflection reduction and recovers the quadratic inequalities by interpolation. Both use rational arithmetic. Recorded output is in [replay.txt](replay.txt).

```sh
python3 -B worksheet.py
python3 -B independent.py
```

The proof uses the exchange and star identities of the starting fermionic cylinder paper and builds on its limitation note. The worksheets certify the obstruction. They do not establish a manual gap bound. Exploratory files in the local research subdirectory are unnecessary for the proof.
