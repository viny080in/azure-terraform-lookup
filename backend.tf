terraform {
  backend "azurerm" {
    resource_group_name  = "rg-tfstate-lookup"
    storage_account_name = "sttflookup3fd26759"
    container_name       = "tfstate"
    key                  = "azure-terraform-lookup.tfstate"
    use_azuread_auth     = true
  }
}
