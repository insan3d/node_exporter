def test_node_exporter_binary_exists(host):
    f = host.file("/usr/local/bin/node_exporter")
    assert f.exists
    assert f.is_file

def test_node_exporter_user_exists(host):
    u = host.user("node_exporter")
    assert u.exists

def test_node_exporter_service_active(host):
    s = host.service("node_exporter.service")
    assert s.is_enabled
    assert s.is_running
