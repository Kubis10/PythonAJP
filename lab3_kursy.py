"""
Rejestr kursów – Programowanie w Python (Laboratorium nr 3)

Uzasadnienie doboru struktur danych:
1. Słownik (dict) – służy do powiązania unikalnej nazwy kursu (klucz: str)
   ze zbiorem zapisanych studentów (wartość: set[int]). Pozwala na szybkie
   wyszukiwanie kursu po nazwie w średnim czasie O(1).
2. Zbiór (set) – przechowuje identyfikatory studentów zapisanych na dany kurs.
   Gwarantuje automatyczną unikalność elementów (brak duplikatów) oraz umożliwia
   natychmiastowe sprawdzanie przynależności (O(1)) i bezpośrednie wykonywanie
   operacji matematycznych na zbiorach: części wspólnej (&) oraz różnicy
   symetrycznej (^).

Dlaczego lista (list) byłaby mniej odpowiednia niż zbiór (set)?
- Lista dopuszcza duplikaty, więc przed każdym dodaniem studenta trzeba byłoby
  ręcznie sprawdzać, czy już na niej jest (operacja O(n)).
- Operacje porównywania dwóch kursów (część wspólna, różnica symetryczna)
  wymagałyby pisania pętli zagnieżdżonych lub ręcznej konwersji na zbiory.
- Kolejność zapisu studentów nie ma tu znaczenia, więc indeksowanie listy
  jest zbędne.
"""


def pobierz_id_studenta() -> int | None:
    """Pobiera i waliduje identyfikator studenta (dodatnia liczba całkowita)."""
    wejscie = input("Podaj ID studenta (liczba całkowita dodatnia): ").strip()
    try:
        student_id = int(wejscie)
        if student_id <= 0:
            print("Błąd: ID studenta musi być liczbą większą od zera.")
            return None
        return student_id
    except ValueError:
        print("Błąd: Niepoprawny format ID. Podaj liczbę całkowitą.")
        return None


def pobierz_nazwe_kursu(kursy: dict[str, set[int]], komunikat: str = "Podaj nazwę kursu: ") -> str | None:
    """Pobiera nazwę kursu i sprawdza, czy istnieje w rejestrze."""
    nazwa = input(komunikat).strip()
    if nazwa not in kursy:
        print(f"Błąd: Kurs '{nazwa}' nie istnieje w rejestrze.")
        return None
    return nazwa


def wyswietl_kursy(kursy: dict[str, set[int]]) -> None:
    """1. Wyświetla wszystkie kursy oraz liczbę zapisanych studentów."""
    if not kursy:
        print("Brak kursów w rejestrze.")
        return

    print("\n--- Lista kursów ---")
    for nazwa, studenci in kursy.items():
        liczba = len(studenci)
        if liczba == 0:
            print(f"- {nazwa}: 0 studentów (brak zapisanych)")
        else:
            posortowani = sorted(studenci)
            print(f"- {nazwa}: {liczba} studentów {posortowani}")


def dodaj_studenta(kursy: dict[str, set[int]]) -> None:
    """2. Dodaje studenta do wskazanego kursu."""
    nazwa = pobierz_nazwe_kursu(kursy)
    if nazwa is None:
        return

    student_id = pobierz_id_studenta()
    if student_id is None:
        return

    if student_id in kursy[nazwa]:
        print(f"Informacja: Student o ID {student_id} jest już zapisany na kurs '{nazwa}'.")
    else:
        kursy[nazwa].add(student_id)
        print(f"Sukces: Dodano studenta {student_id} do kursu '{nazwa}'.")


def usun_studenta(kursy: dict[str, set[int]]) -> None:
    """3. Usuwa studenta ze wskazanego kursu."""
    nazwa = pobierz_nazwe_kursu(kursy)
    if nazwa is None:
        return

    if not kursy[nazwa]:
        print(f"Informacja: Kurs '{nazwa}' nie ma żadnych zapisanych studentów.")
        return

    student_id = pobierz_id_studenta()
    if student_id is None:
        return

    if student_id not in kursy[nazwa]:
        print(f"Informacja: Student o ID {student_id} nie jest zapisany na kurs '{nazwa}'.")
    else:
        kursy[nazwa].remove(student_id)
        print(f"Sukces: Usunięto studenta {student_id} z kursu '{nazwa}'.")


def wyswietl_kursy_studenta(kursy: dict[str, set[int]]) -> None:
    """4. Wyświetla wszystkie kursy, na które zapisany jest wybrany student."""
    student_id = pobierz_id_studenta()
    if student_id is None:
        return

    kursy_studenta = [nazwa for nazwa, studenci in kursy.items() if student_id in studenci]

    if kursy_studenta:
        print(f"Student {student_id} jest zapisany na kursy: {', '.join(kursy_studenta)}")
    else:
        print(f"Student {student_id} nie jest zapisany na żaden kurs.")


def wyswietl_wspolnych_studentow(kursy: dict[str, set[int]]) -> None:
    """5. Wyświetla studentów zapisanych na oba wskazane kursy (część wspólna)."""
    kurs1 = pobierz_nazwe_kursu(kursy, "Podaj nazwę pierwszego kursu: ")
    if kurs1 is None:
        return

    kurs2 = pobierz_nazwe_kursu(kursy, "Podaj nazwę drugiego kursu: ")
    if kurs2 is None:
        return

    wspolni = kursy[kurs1] & kursy[kurs2]

    if wspolni:
        print(f"Studenci zapisani na oba kursy ('{kurs1}' i '{kurs2}'): {sorted(wspolni)}")
    else:
        print(f"Brak wspólnych studentów dla kursów '{kurs1}' i '{kurs2}'.")


def wyswietl_roznice_symetryczna(kursy: dict[str, set[int]]) -> None:
    """6. Wyświetla studentów zapisanych na dokładnie jeden z dwóch kursów."""
    kurs1 = pobierz_nazwe_kursu(kursy, "Podaj nazwę pierwszego kursu: ")
    if kurs1 is None:
        return

    kurs2 = pobierz_nazwe_kursu(kursy, "Podaj nazwę drugiego kursu: ")
    if kurs2 is None:
        return

    dokladnie_jeden = kursy[kurs1] ^ kursy[kurs2]

    if dokladnie_jeden:
        print(f"Studenci zapisani na dokładnie jeden z kursów ('{kurs1}' lub '{kurs2}'): {sorted(dokladnie_jeden)}")
    else:
        print(f"Brak studentów zapisanych wyłącznie na jeden z kursów '{kurs1}' i '{kurs2}'.")


def wyswietl_menu() -> None:
    """Wyświetla główne menu programu."""
    print("\n========== REJESTR KURSÓW ==========")
    print("1. Wyświetl kursy i liczbę zapisanych studentów")
    print("2. Dodaj studenta do kursu")
    print("3. Usuń studenta z kursu")
    print("4. Wyświetl kursy wybranego studenta")
    print("5. Wyświetl studentów zapisanych na oba wskazane kursy")
    print("6. Wyświetl studentów zapisanych na dokładnie jeden z dwóch kursów")
    print("7. Zakończ program")


def main() -> None:
    kursy: dict[str, set[int]] = {
        "Python": {101, 102, 103},
        "Bazy danych": {102, 104},
        "Sieci": {101, 104, 105},
    }

    while True:
        wyswietl_menu()
        wybor = input("Wybierz opcję (1-7): ").strip()

        if wybor == "1":
            wyswietl_kursy(kursy)
        elif wybor == "2":
            dodaj_studenta(kursy)
        elif wybor == "3":
            usun_studenta(kursy)
        elif wybor == "4":
            wyswietl_kursy_studenta(kursy)
        elif wybor == "5":
            wyswietl_wspolnych_studentow(kursy)
        elif wybor == "6":
            wyswietl_roznice_symetryczna(kursy)
        elif wybor == "7":
            print("Zakończono działanie programu.")
            break
        else:
            print("Błąd: Nieprawidłowy wybór. Wpisz liczbę od 1 do 7.")


if __name__ == "__main__":
    main()
