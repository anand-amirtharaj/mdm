-- =====================================================
-- MDM BOOTSTRAP LOADER (ALL SEED DATA IN ONE FILE)
-- =====================================================

-- =====================================================
-- 1. CONFIG SEEDS
-- =====================================================

-- SOURCE REGISTRY
INSERT INTO mdm_config.source_registry VALUES
('CTMS_A','SITE','delta','/mnt/raw/ctms_a/site',true,1,'v1',current_timestamp(),current_timestamp()),
('CTMS_B','SITE','delta','/mnt/raw/ctms_b/site',true,2,'v1',current_timestamp(),current_timestamp());

-- ENTITY MAPPING
INSERT INTO mdm_config.source_entity_mapping VALUES
('CTMS_A','SITE','SITE_NM','site_name','rename',NULL,true,'v1',current_timestamp()),
('CTMS_B','SITE','SITE_NAME','site_name','rename',NULL,true,'v1',current_timestamp()),
('CTMS_A','SITE','CITY_NM','city','rename',NULL,true,'v1',current_timestamp());

-- STANDARDIZATION
INSERT INTO mdm_config.standardization_config VALUES
('SITE','site_name','lowercase',NULL,1,true,'v1',current_timestamp()),
('SITE','site_name','trim',NULL,2,true,'v1',current_timestamp()),
('SITE','city','lowercase',NULL,1,true,'v1',current_timestamp());

-- SCHEMA PROFILE
INSERT INTO mdm_config.source_schema_profile VALUES
('CTMS_A','SITE','SITE_NM','STRING',true,array('Apollo Hospital'),'v1',current_timestamp()),
('CTMS_A','SITE','CITY_NM','STRING',true,array('Bangalore'),'v1',current_timestamp());

-- BLOCKING CONFIG
INSERT INTO mdm_config.blocking_config VALUES
('SITE','exact',array('site_name'),map(),true,'v1',current_timestamp());

-- FEATURE CONFIG
INSERT INTO mdm_config.feature_config VALUES
('SITE','name_similarity','string_sim',array('site_name'),'jaro',0.8,true,'v1');

-- MODEL CONFIG
INSERT INTO mdm_config.model_config VALUES
('SITE','gbm_model','v1','sklearn','v1',true,'30d',current_timestamp());

-- THRESHOLD CONFIG
INSERT INTO mdm_config.threshold_config VALUES
('SITE',0.85,0.65,0.5,0.0,'v1',current_timestamp());

-- SURVIVORSHIP CONFIG
INSERT INTO mdm_config.survivorship_config VALUES
('SITE','site_name','source_priority',array('CTMS_A','CTMS_B'),map(),true,'v1');

-- ENTITY CONFIG
INSERT INTO mdm_config.entity_config VALUES
('SITE',true,true,false,'graph',true,true,true);


-- =====================================================
-- 2. RAW DATA SEEDS
-- =====================================================

INSERT INTO mdm_raw.site VALUES
('CTMS_A','S1','{"SITE_NM":"Apollo Hospital","CITY_NM":"Bangalore"}',
 'Apollo Hospital','Bangalore',NULL,NULL,NULL,NULL,
 'batch_1',current_timestamp()),

('CTMS_B','S2','{"SITE_NAME":"Apollo Hosp","CITY":"Bangalore"}',
 'Apollo Hosp','Bangalore',NULL,NULL,NULL,NULL,
 'batch_1',current_timestamp());

INSERT INTO mdm_raw.investigator VALUES
('CTMS_A','I1','{"FIRST_NAME":"John","LAST_NAME":"Doe"}',
 'John','Doe','john@test.com','123456','batch_1',current_timestamp());

INSERT INTO mdm_raw.study VALUES
('CTMS_A','ST1','{"STUDY_CODE":"ABC123"}',
 'ABC123','Cancer Study','P001','Pfizer','Phase 2',
 'batch_1',current_timestamp());


-- =====================================================
-- BOOTSTRAP COMPLETE
-- =====================================================
SELECT 'MDM BOOTSTRAP COMPLETED SUCCESSFULLY' AS status;