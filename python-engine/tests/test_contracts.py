from app.contracts import Plan,Step
def test_plan_contract():
    p=Plan(goal="support",steps=[Step(id="s1",action="get_customer",arguments={"id":"C1"})])
    assert p.steps[0].action=="get_customer"
