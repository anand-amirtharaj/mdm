from mdm_framework.runtime.realtime_runner import RealtimeRunner


runner = RealtimeRunner(model_path="models/mdm_model_v1")

sample_record = {
    "source_system": "CTMS_A",
    "source_id": "INV123",
    "entity_type": "INVESTIGATOR",
    "first_name": "John",
    "last_name": "Smith",
    "email": "john.smith@test.com"
}

result = runner.run(sample_record, thresholds={
    "match": 0.85,
    "review": 0.65
})

print(result)