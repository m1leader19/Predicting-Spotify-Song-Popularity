import pandas as pd

df = pd.read_csv("spotify_data clean.csv")

df["track_name_lower"] = df["track_name"].fillna("").astype(str).str.strip().str.lower()
df["artist_name_lower"] = df["artist_name"].fillna("").astype(str).str.strip().str.lower()

INFO_COLS = ["artist_name", "track_name", "track_popularity",
             "album_name", "album_release_date", "explicit", "track_duration_min"]

def print_song_info(song_rows: pd.DataFrame):
    if song_rows.empty:
        print("Nuk u gjet info për këtë këngë.")
        return
    print(song_rows[INFO_COLS].to_string(index=False))

def print_song_list(shown: pd.DataFrame, artist_key: str):
    print(f"\nPo tregoj {len(shown)} këngë për {artist_key.title()}:\n")
    for i, row in enumerate(shown.itertuples(index=False), start=1):
        print(f"{i}. {row.track_name} — Popullariteti: {row.track_popularity}")

def artist_mode(artist_key: str):
    artist_all = (
        df[df["artist_name_lower"] == artist_key][["track_name", "track_name_lower", "track_popularity"]]
        .sort_values(by="track_popularity", ascending=False)
        .reset_index(drop=True)
    )

    if artist_all.empty:
        print("Ky artist nuk u gjet.")
        return "back"

    shown_n = 5
    shown = artist_all.head(shown_n)

    print(f"{artist_key.title()} — ka gjithsej {len(artist_all)} këngë në dataset.")
    print_song_list(shown, artist_key)

    while True:
        cmd = input(
            " Komanda (numër / emër kënge / 'how many song you want to see (more 'numër')' / 'all' / 'back' / 'reset' / 'end'): "
        ).strip()

        cmd_l = cmd.lower().strip()

        if cmd_l in ["end", "fund"]:
            print(" Programi u mbyll. Faleminderit që e përdore ")
            return "end"

        if cmd_l == "reset":
            print(" Rifillim i programit...")
            return "reset"

        if cmd_l in ["back", "artist", "tjeter", "tjetër"]:
            print(" Kthehu te kërkimi kryesor.")
            return "back"

        if cmd_l.startswith("more "):
            parts = cmd_l.split()
            if len(parts) == 2 and parts[1].isdigit():
                shown_n = int(parts[1])
                if shown_n <= 0:
                    print("Numër i pavlefshëm.")
                    continue
                shown = artist_all.head(shown_n)
                print_song_list(shown, artist_key)
                continue
            else:
                print("Përdor: more 10")
                continue

        if cmd_l in ["all", "te gjitha", "të gjitha"]:
            shown = artist_all.copy()
            print_song_list(shown, artist_key)
            continue

        if cmd_l.isdigit():
            idx = int(cmd_l) - 1
            if 0 <= idx < len(shown):
                song_name_lower = shown.iloc[idx]["track_name_lower"]
                song_info = df[
                    (df["artist_name_lower"] == artist_key) &
                    (df["track_name_lower"] == song_name_lower)
                ]
                print(f"Informacion për këngën: {shown.iloc[idx]['track_name']}\n")
                print_song_info(song_info)
            else:
                print("Numër i pavlefshëm (jashtë listës së shfaqur).")
            continue

        exact = artist_all[artist_all["track_name_lower"] == cmd_l]
        if len(exact) == 1:
            song_name_lower = exact.iloc[0]["track_name_lower"]
            song_info = df[
                (df["artist_name_lower"] == artist_key) &
                (df["track_name_lower"] == song_name_lower)
            ]
            print(f"Informacion për këngën: {exact.iloc[0]['track_name']}")
            print_song_info(song_info)
            continue

        matches = artist_all[
            artist_all["track_name_lower"].str.contains(cmd_l, case=False, na=False, regex=False)
        ]

        if matches.empty:
            print("Nuk u gjet ajo këngë te ky artist. Provo emër tjetër, ose 'more 10', 'all', 'back'.")
            continue

        print(f"Gjeta {len(matches)} përputhje. Zgjidh me numër:")
        preview = matches.head(10).reset_index(drop=True)
        for i, row in enumerate(preview.itertuples(index=False), start=1):
            print(f"{i}. {row.track_name} — Popullariteti: {row.track_popularity}")

        pick = input("Numri (ose 'jo' për anulim): ").lower().strip()
        if pick.isdigit():
            p = int(pick) - 1
            if 0 <= p < len(preview):
                song_name_lower = preview.iloc[p]["track_name_lower"]
                song_info = df[
                    (df["artist_name_lower"] == artist_key) &
                    (df["track_name_lower"] == song_name_lower)
                ]
                print(f"Informacion për këngën: {preview.iloc[p]['track_name']}")
                print_song_info(song_info)
            else:
                print("Numër i pavlefshëm.")
        else:
            print("OK, u anulua.")

print(" Mirësevjen në Spotify Popularity Finder!")
print("Shkruaj 'reset' për ta nisur nga fillimi ose 'end' / 'fund' për ta mbyllur.")

while True:
    user_input = input("Shkruaj emrin e këngës ose artistit: ").lower().strip()

    if user_input in ["end", "fund"]:
        print("Programi u mbyll. Faleminderit që e përdore,")
        break
    if user_input == "reset":
        print("Programi po rifillon...")
        continue

    if user_input in df["track_name_lower"].values:
        song_data = df[df["track_name_lower"] == user_input]
        print("Rezultatet për këngën:")
        print(song_data[["artist_name", "track_name", "track_popularity",
                         "album_name", "album_release_date", "track_duration_min"]].to_string(index=False))
        print("\n──────────────────────────────\n")
        continue

    if user_input in df["artist_name_lower"].values:
        result = artist_mode(user_input)
        if result == "end":
            break
        continue

    print("Nuk u gjet asnjë këngë apo artist me këtë emër.")
    print("Provo përsëri ose shkruaj 'reset'.\n──────────────────────────────\n")
