def test_node_exporter_binary_exists(host):
    file = host.file("/usr/local/bin/node_exporter")
    assert file.exists
    assert file.is_file

def test_node_exporter_group_exists(host):
    group = host.user("node_exporter")
    assert group.exists

def test_node_exporter_user_exists(host):
    user = host.user("node_exporter")
    assert user.exists

def test_node_exporter_socket_active(host):
    socket = host.service("node_exporter.socket")
    assert socket.is_enabled
    assert socket.is_running

def test_node_exporter_service_active(host):
    service = host.service("node_exporter.service")
    assert service.is_enabled
    assert service.is_running

def test_node_exporter_metrics_endpoint(host):
    cmd = host.run("curl -s --fail http://127.0.0.1:9100/metrics")
    assert cmd.rc == 0
    assert "node_exporter_build_info" in cmd.stdout
