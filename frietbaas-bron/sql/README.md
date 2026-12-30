# Databasewijzigingen klas 2 (ter info, al uitgevoerd in Supabase)
- 22-12-2026 `klas2_ranglijst_level2`: functie `klas2_leaderboard` telt sterren en punten van dag 1-4 en 6-9 (was: alleen 1-4). Checkpoints (dag 5 en 10) tellen nooit mee. Terugdraaien: in de functie `array['1','2','3','4','6','7','8','9']` weer `array['1','2','3','4']` maken.
- 23-12-2026 `klas2_ranglijst_level3`: `klas2_leaderboard` telt nu ook dag 11-14. Checkpoint 3 (dag 15) telt niet mee. Terugdraaien: `'11','12','13','14'` uit beide lijsten halen.
- 29-12-2026 `klas2_ranglijst_level4`: `klas2_leaderboard` telt nu ook dag 16-19. Checkpoint 4 (dag 20) telt niet mee. Terugdraaien: `'16','17','18','19'` uit beide lijsten halen. Bij level 5 komen '21' t/m '24' erbij.
- 30-12-2026 `klas2_ranglijst_level5`: `klas2_leaderboard` telt nu ook dag 21-24. Checkpoint 5 (dag 25) telt niet mee. Terugdraaien: `'21','22','23','24'` uit beide lijsten halen.
