from azure.identity import DefaultAzureCredential
from azure.ai.ml import MLClient

subscription_id = "ff384676-8100-4794-a068-eaf4c4d8a934"
resource_group = "MLOPS_RG"
workspace_name = "MLOPS-Workspace"

ml_client = MLClient(
    DefaultAzureCredential(),
    subscription_id,
    resource_group,
    workspace_name
)

print("Successfully connected to Azure ML workspace!")