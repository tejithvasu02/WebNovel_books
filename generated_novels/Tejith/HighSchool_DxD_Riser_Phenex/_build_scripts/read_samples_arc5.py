for i in [93, 94, 96, 98, 99, 101, 108, 116, 118]:
    with open(f"c:/Users/Tejith/Downloads/books web scraping/generated_novels/HighSchool_DxD_Riser_Phenex/chapters/chapter_{i:03d}.md", "r", encoding="utf-8") as f:
        print(f"=== CH {i:03d} ===")
        print(f.read().strip())
        print()
