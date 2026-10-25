from urllib.parse import urljoin,urlsplit
import pytest
from app import RecordLink,db
from tests.test_app import app,client,login
from tests.test_incident_hierarchy import _incident

@pytest.mark.parametrize('destination',[
    'https://evil.example/path','//evil.example/path','///evil.example/path',
    '/\\evil.example/path','/\\/evil.example/path','javascript:alert(1)',
    '/\t/evil.example/path','/\r\n/evil.example/path',
    '/tickets/incident?filter=open','/dashboard',
])
def test_relationship_delete_next_stays_on_application_origin(client,app,destination):
    login(client)
    _,parent_id,parent_number=_incident(client,app,'Alert triage parent')
    _,child_id,_=_incident(client,app,'Alert triage child',parent_incident=parent_number)
    with app.app_context():
        identifier=RecordLink.query.filter_by(source_id=child_id,link_type='parent_incident').one().id
    response=client.post(f'/record-links/{identifier}/delete',data={'next':destination})
    assert response.status_code==302
    assert urlsplit(urljoin('https://serviceops.wijesundara.com/',response.location)).hostname=='serviceops.wijesundara.com'
    if destination in ('/tickets/incident?filter=open','/dashboard'):
        assert response.location==destination
    else:
        assert response.location==f'/ticket/{child_id}'
    with app.app_context():
        assert db.session.get(RecordLink,identifier) is None
