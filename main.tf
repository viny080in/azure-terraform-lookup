resource "azurerm_service_plan" "existing" {
  name                = "ASP-rgtemp2manual-9ca7"
  resource_group_name = "rg-temp2-manual"
  location            = var.location
  os_type             = "Linux"
  sku_name            = "F1"

  tags = {
    Temp2 = "WebApp"
  }
}

resource "azurerm_linux_web_app" "existing" {
  name                = "temp2-webapp"
  resource_group_name = "rg-temp2-manual"
  location            = var.location
  service_plan_id     = azurerm_service_plan.existing.id

  https_only                                     = true
  public_network_access_enabled                  = false
  ftp_publish_basic_authentication_enabled       = false
  webdeploy_publish_basic_authentication_enabled = false

  site_config {
    always_on  = false
    ftps_state = "FtpsOnly"
  }

  tags = {
    Temp2 = "WebApp"
  }
}
