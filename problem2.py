aziza = {"tent", "water", "blanket", "snacks", "lamp"}
dilnoza = {"water", "snacks", "cups", "tea", "rope"}
all_items = aziza | dilnoza
both = aziza & dilnoza
only_aziza = aziza - dilnoza
only_dilnoza = dilnoza - aziza
print(f"All items ({len(all_items)}): {', '.join(sorted(all_items))}")
print(f"Both packed ({len(both)}): {', '.join(sorted(both))}")
print(f"Only Aziza: {','.join(sorted(only_aziza))}")
print(f"Only Dilnoza: {','.join(sorted(only_dilnoza))}")
aziza.discard("snacks")
both = aziza & dilnoza
print(f"Both packed now: {','.join(sorted(both))}")