# Azure Terraform Lookup

## Project Overview
Independent Terraform project for discovering and managing Azure infrastructure.

## Environment
- Azure Subscription: temp2
- Subscription ID: 3fd26759-fac7-4540-9f05-4d4e96006389
- Azure Region: India South Central
- Terraform: 1.17.2
- Azure Provider: azurerm ~> 4.0

## Local Repository
C:\Users\Pitu\Repo\azure-terraform-lookup

## Project Structure
- main.tf: Azure resource definitions
- providers.tf: Azure provider configuration
- versions.tf: Terraform and provider versions
- variables.tf: Input variables
- outputs.tf: Terraform outputs
- terraform.tfvars.example: Example variable values

## Safety
- Uses a separate Terraform state.
- Does not reuse existing Terraform backends.
- Does not modify existing GitHub repositories or Azure DevOps projects.
- Review Terraform plans before applying changes.

## Current Status
Initial Terraform configuration created.
Terraform initialization pending validation.
No Azure resources have been deployed by this project.
## Current Status
- Existing App Service Plan imported into Terraform.
- Existing Linux Web App imported into Terraform.
- Remote Terraform state configured in Azure Storage.
- Terraform plan verified: No changes.
- No existing Azure resources recreated.
