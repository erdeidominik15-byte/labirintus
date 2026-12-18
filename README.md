# Labirintusmegfejtő (BFS)

Egyszerű Python parancssori szkript, amely `.txt` fájlban megadott labirintusban keresi meg a legrövidebb utat `S` és `E` között szélességi kereséssel (BFS).

## Futtatás
python labirintus.py palya.txt

## Jelölések
- `#` – fal
- `.` – szabad út
- `S` – start
- `E` – cél
- `*` – megtalált legrövidebb út

## Példa kimenet
##########
#S...#...#
#.##.#.#.#
#.#....#.#
#.######.#
#.......E#
##########
Lépések száma: 11

## Működés röviden
- A program beolvassa a pályát 2D-s listába, megkeresi az `S` és `E` koordinátáit.
- A `collections.deque` sorral szintenként (BFS) halad, a `visited` halmaz pedig megelőzi a duplikált bejárást és a ciklusokat.

## Verziózás / Változásnapló
- `v0.1` (c1d9cbd) – Minta pálya (`palya.txt`) felvétele.
- `v0.2` (8b302cc) – BFS-alapú `labirintus.py` implementálása.
- `v0.3` (f82b1e0) – Alap `README.md` elkészítése.
- `v1.0` (f8e456a) – Pályakódolás javítása és első leadható állapot.
