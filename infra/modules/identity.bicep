param location string
param identityName string = 'bp-deploy-identity'
param githubRepo string = 'syt-159@335009825/bp@1417414749'
param githubBranch string = 'master'
param appName string
var roleDefinitionId = subscriptionResourceId(
    'microsoft.Authorization/roleDefinitions',
    'de139f84-1756-47ae-9be6-808fbbe84772'
)

resource identity 'Microsoft.ManagedIdentity/userAssignedIdentities@2024-11-30' = {
    name: identityName
    location: location
}

resource federatedCredential 'Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials@2024-11-30' = {
    parent: identity
    name: 'github-actions'
    properties:{
        issuer: 'https://token.actions.githubusercontent.com'
        subject: 'repo:${githubRepo}:ref:refs/heads/${githubBranch}'
        audiences:[
            'api://AzureADTokenExchange'
        ]
    }
}

resource webApp 'Microsoft.Web/sites@2025-03-01' existing = {
    name: appName
}

resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
    name:guid(webApp.id, identity.id, roleDefinitionId)
    scope: webApp
    properties:{
        principalId: identity.properties.principalId
        principalType: 'ServicePrincipal'
        roleDefinitionId: roleDefinitionId
    }
}

resource productionFederatedCredential 'Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials@2024-11-30' = {
    parent: identity
    name: 'github-actions-production'
    properties:{
        issuer: 'https://token.actions.githubusercontent.com'
        subject: 'repo:${githubRepo}:environment:production'
        audiences:[
            'api://AzureADTokenExchange'
        ]
    }
    dependsOn: [
        federatedCredential
    ]
}

output clientId string = identity.properties.clientId
output principalId string = identity.properties.principalId
output tenantId string = identity.properties.tenantId
