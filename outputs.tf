output "app_service_plan_id" {
  value = azurerm_service_plan.existing.id
}

output "web_app_id" {
  value = azurerm_linux_web_app.existing.id
}

output "web_app_default_hostname" {
  value = azurerm_linux_web_app.existing.default_hostname
}
