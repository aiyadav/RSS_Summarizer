#!/usr/bin/env python3
"""Set LLM configuration to use IAM-based Bedrock"""

from database import SessionLocal, SystemConfig

db = SessionLocal()

# Set provider to bedrock_iam
config_item = db.query(SystemConfig).filter(SystemConfig.key == 'llm_provider').first()
if config_item:
    config_item.value = 'bedrock_iam'
else:
    db.add(SystemConfig(key='llm_provider', value='bedrock_iam'))

# Set model to Claude 3 Haiku
config_item = db.query(SystemConfig).filter(SystemConfig.key == 'llm_model').first()
if config_item:
    config_item.value = 'anthropic.claude-3-haiku-20240307-v1:0'
else:
    db.add(SystemConfig(key='llm_model', value='anthropic.claude-3-haiku-20240307-v1:0'))

db.commit()
db.close()

print("Configuration updated to use IAM-based Bedrock with Claude 3 Haiku")
