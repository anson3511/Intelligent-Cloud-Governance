output "resource_group_name" {
  value = azurerm_resource_group.main.name
}

output "function_app_name" {
  value = azurerm_linux_function_app.main.name
}

output "managed_identity_principal_id" {
  value = azurerm_linux_function_app.main.identity[0].principal_id
}