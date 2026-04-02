"""Tests for the MappingManager."""



from anonymisointi.mapping import MappingManager


class TestMappingManager:
    def test_new_entity_gets_placeholder(self):
        m = MappingManager()
        result = m.get_placeholder("PERSON", "Matti Virtanen")
        assert result == "[PERSON-1]"

    def test_same_entity_same_placeholder(self):
        m = MappingManager()
        first = m.get_placeholder("PERSON", "Matti Virtanen")
        second = m.get_placeholder("PERSON", "Matti Virtanen")
        assert first == second

    def test_different_entities_different_placeholders(self):
        m = MappingManager()
        p1 = m.get_placeholder("PERSON", "Matti Virtanen")
        p2 = m.get_placeholder("PERSON", "Anna Korhonen")
        assert p1 != p2
        assert p1 == "[PERSON-1]"
        assert p2 == "[PERSON-2]"

    def test_case_insensitive(self):
        m = MappingManager()
        p1 = m.get_placeholder("PERSON", "Matti Virtanen")
        p2 = m.get_placeholder("PERSON", "matti virtanen")
        assert p1 == p2

    def test_substring_match(self):
        m = MappingManager()
        p1 = m.get_placeholder("PERSON", "Matti Virtanen")
        p2 = m.get_placeholder("PERSON", "Matti")
        assert p1 == p2  # "matti" is substring of "matti virtanen"

    def test_different_entity_types(self):
        m = MappingManager()
        p1 = m.get_placeholder("PERSON", "Acme")
        p2 = m.get_placeholder("ORG", "Acme")
        assert p1 == "[PERSON-1]"
        assert p2 == "[ORG-1]"

    def test_save_and_load(self, tmp_path):
        m = MappingManager()
        m.get_placeholder("PERSON", "Matti Virtanen")
        m.get_placeholder("ORG", "Acme Oy")

        mapping_file = tmp_path / "mapping.json"
        m.save(mapping_file)

        m2 = MappingManager(mapping_file)
        assert m2.get_placeholder("PERSON", "Matti Virtanen") == "[PERSON-1]"
        assert m2.get_placeholder("ORG", "Acme Oy") == "[ORG-1]"

    def test_loaded_mapping_continues_numbering(self, tmp_path):
        m = MappingManager()
        m.get_placeholder("PERSON", "Matti")

        mapping_file = tmp_path / "mapping.json"
        m.save(mapping_file)

        m2 = MappingManager(mapping_file)
        p = m2.get_placeholder("PERSON", "Anna")
        assert p == "[PERSON-2]"

    def test_entity_table(self):
        m = MappingManager()
        m.get_placeholder("PERSON", "Matti Virtanen")
        m.get_placeholder("ORG", "Acme Oy")

        table = m.get_entity_table()
        assert len(table) == 2
        types = {row["type"] for row in table}
        assert "PERSON" in types
        assert "ORG" in types
