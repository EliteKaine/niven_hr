// =============================================================================
// create_collections.js
//
// Drops and re-creates the database, then creates the users, projects and
// contributions collections WITH their $jsonSchema validators.
// (validationLevel strict, validationAction error. Invalid documents will be rejected.)
//
// Run manually via mongosh.
// =============================================================================

db = db.getSiblingDB("elite_community");
db.dropDatabase();

const opts = (schema) => ({
  validator: { $jsonSchema: schema },
  validationLevel: "strict",
  validationAction: "error"
});

// ---- users -----------------------------------------------------------------
db.createCollection("users", opts({
  bsonType: "object",
  required: ["_id", "allegiance", "lastActivity", "joinedAt"],
  additionalProperties: false,
  properties: {
    _id: { bsonType: "string", minLength: 1, description: "User name" },
    allegiance: { bsonType: "string" },
    affiliations: {
      bsonType: "array",
      uniqueItems: true,
      items: { bsonType: "string", minLength: 1, description: "Group (delegation) name" },
      description: "OPTIONAL. Group names; may be an empty array or omitted when the user has no affiliation"
    },
    lastActivity: { bsonType: "date" },
    joinedAt: { bsonType: "date" },
    rank: { bsonType: "string", description: "OPTIONAL" }
  }
}));

// ---- system ---------------------------------------------------------------
db.createCollection("systems", opts({
  bsonType: "object",
  required: ["_id"],
  additionalProperties: false,
  properties: {
    _id: { bsonType: "string", minLength: 1, description: "System name" },
    controller: { bsonType: "string", description: "OPTIONAL" },
    architect: { bsonType: ["string", "null"], description: "OPTIONAL" }
  }
}));

// ---- contributions ---------------------------------------------------------
db.createCollection("contributions", opts({
  bsonType: "object",
  required: ["_id", "userName", "systemName", "merits", "method", "contributedAt"],
  additionalProperties: false,
  properties: {
    _id: { bsonType: "objectId" },
    userName: { bsonType: "string", minLength: 1, description: "users._id" },
    systemName: { bsonType: "string", minLength: 1, description: "systems._id" },
    merits: { bsonType: ["int", "long"] },
    method: { bsonType: "string" },
    contributedAt: { bsonType: "date" },
    source: { bsonType: "string", description: "OPTIONAL. System or project name" }
  }
}));

print("Created collections: " + db.getCollectionNames().sort().join(", "));
