# Databasewijzigingen klas 2 (ter info, al uitgevoerd in Supabase)
- 22-12-2026 `klas2_ranglijst_level2`: functie `klas2_leaderboard` telt sterren en punten van dag 1-4 en 6-9 (was: alleen 1-4). Checkpoints (dag 5 en 10) tellen nooit mee. Terugdraaien: in de functie `array['1','2','3','4','6','7','8','9']` weer `array['1','2','3','4']` maken.
- 23-12-2026 `klas2_ranglijst_level3`: `klas2_leaderboard` telt nu ook dag 11-14. Checkpoint 3 (dag 15) telt niet mee. Terugdraaien: `'11','12','13','14'` uit beide lijsten halen. Bij level 4 komen '16' t/m '19' erbij.
