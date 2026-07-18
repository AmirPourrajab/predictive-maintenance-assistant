import app as app_module

def test_health_endpoint():
    client=app_module.app.test_client()
    response=client.get("/health")
    assert response.status_code==200
    assert response.get_json()["status"]=="healthy"

def test_home_endpoint():
    client=app_module.app.test_client()
    response=client.get("/")
    assert response.status_code==200
    assert response.get_json()["documentation"]=="/docs"
