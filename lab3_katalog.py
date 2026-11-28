"""
Analiza katalogu zasobów – Programowanie w Python (Laboratorium nr 3)

Uzasadnienie doboru struktur danych:
1. Lista (list[dict]) – przechowuje kolekcję zasobów w określonej kolejności
   i pozwala na łatwe iterowanie, filtrowanie oraz tworzenie nowych list wynikowych.
2. Słownik (dict) – reprezentuje pojedynczy zasób, mapując czytelne nazwy pól
   ("tytul", "rok", "tagi") na ich wartości. Zapewnia szybki dostęp do atrybutów O(1).
3. Zbiór (set[str]) – przechowuje tagi przypisane do zasobu oraz zbiór wszystkich
   unikalnych tagów w katalogu. Gwarantuje brak duplikatów i umożliwia szybkie
   sprawdzanie przynależności (in) w czasie O(1) oraz operacje zbiorowe.
"""

from typing import Any

Resource = dict[str, Any]


def show_catalog(catalog: list[Resource]) -> None:
    """Wyświetla wszystkie zasoby z katalogu."""
    if not catalog:
        print("Katalog jest pusty.")
        return

    print("\n--- Katalog zasobów ---")
    for item in catalog:
        tags_str = ", ".join(sorted(item["tagi"])) if item["tagi"] else "brak"
        print(f"- {item['tytul']} ({item['rok']}) | Tagi: {tags_str}")


def search_by_title_or_year(catalog: list[Resource], query: str) -> list[Resource]:
    """Wyszukuje zasoby po fragmencie tytułu (bez rozróżniania wielkości liter) lub dokładnym roku."""
    query_clean = query.strip().lower()
    if not query_clean:
        return []

    results: list[Resource] = []
    for item in catalog:
        if query_clean in item["tytul"].lower() or query_clean == str(item["rok"]):
            results.append(item)
    return results


def all_tags(catalog: list[Resource]) -> set[str]:
    """Zwraca zbiór wszystkich unikalnych tagów występujących w katalogu."""
    tags: set[str] = set()
    for item in catalog:
        tags.update(item["tagi"])
    return tags


def find_by_tag(catalog: list[Resource], tag: str) -> list[Resource]:
    """Zwraca nową listę zasobów posiadających wskazany tag."""
    tag_clean = tag.strip().lower()
    return [
        item for item in catalog
        if any(t.lower() == tag_clean for t in item["tagi"])
    ]


def find_by_two_tags(catalog: list[Resource], tag1: str, tag2: str) -> list[Resource]:
    """Wyznacza zasoby wspólne dla dwóch wskazanych tagów."""
    t1 = tag1.strip().lower()
    t2 = tag2.strip().lower()
    return [
        item for item in catalog
        if {t.lower() for t in item["tagi"]}.issuperset({t1, t2})
    ]


def filter_by_min_year(catalog: list[Resource], min_year: int) -> list[Resource]:
    """Tworzy nową listę zasobów wydanych od podanego roku, bez modyfikacji oryginału."""
    return [item for item in catalog if item["rok"] >= min_year]


def demo_mutability_and_copies() -> None:
    """Demonstracja różnicy między aliasem (przypisaniem) a kopią listy oraz == vs is."""
    print("\n--- Demonstracja mutowalności, kopii, == oraz is ---")
    oryginal = ["Solaris", "Diuna"]
    alias = oryginal
    kopia = oryginal.copy()

    alias.append("Lalka")

    print("oryginal:", oryginal)
    print("kopia:   ", kopia)
    print("oryginal is alias:", oryginal is alias)
    print("oryginal == kopia:", oryginal == kopia)

    # Alias wskazuje tę samą listę, a copy() tworzy nową, płytką kopię.
    # Operator is porównuje tożsamość obiektów, a == ich zawartość.


def run_tests(catalog: list[Resource]) -> None:
    """Uruchamia testy przypadków brzegowych wymaganych w zadaniu."""
    print("\n--- Testy przypadków brzegowych ---")

    assert find_by_tag(catalog, "Horror") == [], "Nieistniejący tag powinien zwrócić pustą listę."
    print("[OK] Wyszukiwanie nieistniejącego tagu")

    wspolne = find_by_two_tags(catalog, "SF", "klasyka")
    brak_wspolnych = find_by_two_tags(catalog, "fantasy", "obyczajowa")
    assert len(wspolne) >= 1, "Powinny istnieć zasoby wspólne dla SF i klasyka."
    assert brak_wspolnych == [], "Dla fantasy i obyczajowa nie powinno być części wspólnej."
    print("[OK] Część wspólna dwóch tagów (istniejąca i pusta)")

    single_catalog = [catalog[0]]
    assert len(all_tags(single_catalog)) == len(catalog[0]["tagi"])
    assert len(search_by_title_or_year(single_catalog, "Solaris")) == 1
    print("[OK] Katalog jednoelementowy")

    empty_catalog: list[Resource] = []
    assert all_tags(empty_catalog) == set()
    assert find_by_tag(empty_catalog, "SF") == []
    assert search_by_title_or_year(empty_catalog, "1961") == []
    print("[OK] Pusty katalog")

    snapshot = catalog.copy()
    filtered = filter_by_min_year(catalog, 1960)
    assert catalog == snapshot, "Katalog źródłowy nie powinien zostać zmodyfikowany."
    assert filtered is not catalog, "Wynik filtrowania powinien być nową listą."
    print("[OK] Filtrowanie nie modyfikuje oryginalnego katalogu")


def show_menu() -> None:
    print("\n========== KATALOG ZASOBÓW ==========")
    print("1. Wyświetl cały katalog")
    print("2. Wyszukaj zasoby po tytule lub roku")
    print("3. Wyświetl wszystkie unikalne tagi")
    print("4. Znajdź zasoby z wybranym tagiem")
    print("5. Wyznacz zasoby wspólne dla dwóch tagów")
    print("6. Utwórz nową listę zasobów od wskazanego roku (bez zmiany oryginału)")
    print("7. Demonstracja mutowalności i kopii")
    print("8. Uruchom testy przypadków brzegowych")
    print("9. Zakończ program")


def main() -> None:
    zasoby: list[Resource] = [
        {"tytul": "Solaris", "rok": 1961, "tagi": {"SF", "klasyka"}},
        {"tytul": "Diuna", "rok": 1965, "tagi": {"SF", "przygoda"}},
        {"tytul": "Lalka", "rok": 1890, "tagi": {"klasyka", "obyczajowa"}},
        {"tytul": "Rok 1984", "rok": 1949, "tagi": {"SF", "klasyka", "dystopia"}},
        {"tytul": "Hobbit", "rok": 1937, "tagi": {"fantasy", "przygoda", "klasyka"}},
        {"tytul": "Wiedźmin: Ostatnie życzenie", "rok": 1993, "tagi": {"fantasy", "przygoda"}},
    ]

    while True:
        show_menu()
        wybor = input("Wybierz opcję (1-9): ").strip()

        if wybor == "1":
            show_catalog(zasoby)
        elif wybor == "2":
            fraza = input("Podaj fragment tytułu lub rok wydania: ")
            wyniki = search_by_title_or_year(zasoby, fraza)
            show_catalog(wyniki)
        elif wybor == "3":
            tagi = all_tags(zasoby)
            if tagi:
                print("Unikalne tagi:", ", ".join(sorted(tagi)))
            else:
                print("Brak tagów w katalogu.")
        elif wybor == "4":
            tag = input("Podaj tag: ")
            wyniki = find_by_tag(zasoby, tag)
            show_catalog(wyniki)
        elif wybor == "5":
            tag1 = input("Podaj pierwszy tag: ")
            tag2 = input("Podaj drugi tag: ")
            wyniki = find_by_two_tags(zasoby, tag1, tag2)
            show_catalog(wyniki)
        elif wybor == "6":
            rok_str = input("Podaj minimalny rok wydania: ").strip()
            try:
                min_rok = int(rok_str)
                nowa_lista = filter_by_min_year(zasoby, min_rok)
                print(f"\nNowa lista (rok >= {min_rok}):")
                show_catalog(nowa_lista)
                print(f"Liczba elementów w oryginale: {len(zasoby)}, w nowej liście: {len(nowa_lista)}")
            except ValueError:
                print("Błąd: Rok musi być liczbą całkowitą.")
        elif wybor == "7":
            demo_mutability_and_copies()
        elif wybor == "8":
            run_tests(zasoby)
        elif wybor == "9":
            print("Zakończono działanie programu.")
            break
        else:
            print("Błąd: Wybierz poprawną opcję (1-9).")


if __name__ == "__main__":
    main()
