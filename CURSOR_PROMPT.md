# Cursor AI Prompt: Build Remote Hevy MCP Server

Copy and paste this entire prompt into Cursor to build your remote MCP server.

---

## Project Goal

Create a **production-ready remote MCP (Model Context Protocol) server** that:
- Connects to Hevy fitness API
- Exposes workout data and analysis through MCP tools
- Uses SSE (Server-Sent Events) transport for remote access
- Can be hosted on hevy-mcp.outtram.com
- Works with Claude Desktop (not mobile - mobile doesn't support MCP yet)

## Technical Requirements

### 1. Tech Stack
- **Runtime:** Node.js 20+ with TypeScript
- **Framework:** Express.js or Fastify
- **MCP SDK:** @modelcontextprotocol/sdk (official package)
- **Transport:** SSE (Server-Sent Events) - NOT stdio
- **API Client:** Axios or Fetch for Hevy API calls
- **Deployment:** Vercel-ready (or Cloudflare Workers compatible)

### 2. Project Structure
```
hevy-mcp-server/
├── src/
│   ├── index.ts              # Main server entry point
│   ├── mcp-server.ts         # MCP server implementation
│   ├── hevy-api.ts           # Hevy API client
│   ├── tools/
│   │   ├── workouts.ts       # Workout-related tools
│   │   ├── routines.ts       # Routine-related tools
│   │   ├── analysis.ts       # Recovery & recommendation tools
│   │   └── index.ts          # Tool registry
│   ├── types/
│   │   ├── hevy.ts           # Hevy API types
│   │   └── mcp.ts            # MCP types
│   └── utils/
│       ├── recovery.ts       # Recovery calculation logic
│       └── scoring.ts        # Workout scoring logic
├── package.json
├── tsconfig.json
├── .env.example
├── vercel.json               # Vercel deployment config
├── README.md
└── Dockerfile (optional)
```

### 3. MCP Tools to Implement

#### Workout Tools
- **get-workouts**
  - Parameters: `page?: number, pageSize?: number`
  - Returns: List of recent workouts with exercises

- **get-workout**
  - Parameters: `workoutId: string`
  - Returns: Detailed workout information

- **create-workout**
  - Parameters: `title: string, startTime: string, endTime: string, exercises: Exercise[]`
  - Returns: Created workout with ID

#### Routine Tools
- **get-routines**
  - Parameters: `page?: number, pageSize?: number`
  - Returns: List of saved routines

- **get-routine**
  - Parameters: `routineId: string`
  - Returns: Detailed routine information

#### Analysis Tools (Smart Features)
- **analyze-recovery**
  - Parameters: `workoutCount?: number` (defaults to 50)
  - Returns: Recovery status for each muscle group with percentages

- **recommend-workout**
  - Parameters: `excludeMuscles?: string[]`
  - Returns: Scored list of recommended routines with reasoning

- **get-exercise-templates**
  - Parameters: `page?: number, pageSize?: number, search?: string`
  - Returns: Available exercise templates

### 4. Hevy API Integration

**Base URL:** `https://api.hevyapp.com/v1`
**Authentication:** Header `api-key: <HEVY_API_KEY>`

Key endpoints:
- `GET /workouts?page=1&pageSize=10`
- `GET /workouts/{id}`
- `GET /routines`
- `GET /routines/{id}`
- `GET /exercise_templates`
- `POST /workouts`
- `PUT /workouts/{id}`

### 5. Analysis Logic (Copy from existing app.py)

**Muscle Group Mapping:**
Map exercise names (case-insensitive) to muscle groups. For example:
- "bench press" → ["chest", "triceps", "shoulders"]
- "squat" → ["quads", "glutes"]
- "pull up" → ["back", "biceps"]

See app.py lines 29-99 for complete mapping.

**Recovery Hours:**
```typescript
const RECOVERY_HOURS = {
  chest: 48, back: 48, shoulders: 48,
  biceps: 48, triceps: 48, quads: 72,
  hamstrings: 72, glutes: 72, calves: 48,
  core: 24, cardio: 24
};
```

**Recommendation Algorithm:**
Score each routine based on:
1. **Recovery Score (50%):** Average recovery % across muscle groups
2. **Frequency Score (30%):** How under-trained the muscles are this week
3. **Recency Score (20%):** Days since last performing this routine

### 6. Security Requirements

- Environment variable for `HEVY_API_KEY`
- Optional `MCP_AUTH_TOKEN` to secure the MCP endpoint
- HTTPS only (enforced)
- Rate limiting: 100 requests per minute per IP
- Input validation on all parameters
- CORS configuration for Claude Desktop origin
- Helmet.js for security headers

### 7. Server Implementation

The server must:
- Implement MCP SSE transport using `@modelcontextprotocol/sdk`
- Expose SSE endpoint at `/sse`
- Health check endpoint at `/health`
- Handle MCP protocol messages (initialize, list_tools, call_tool)
- Return proper MCP response formats
- Handle errors gracefully with appropriate error messages

### 8. Environment Variables

```env
HEVY_API_KEY=your_hevy_api_key_here
MCP_AUTH_TOKEN=optional_auth_token_for_security
PORT=3000
NODE_ENV=production
ALLOWED_ORIGINS=*
```

### 9. Deployment Configuration

**For Vercel (vercel.json):**
```json
{
  "version": 2,
  "builds": [
    {
      "src": "dist/index.js",
      "use": "@vercel/node"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "dist/index.js"
    }
  ],
  "env": {
    "HEVY_API_KEY": "@hevy_api_key",
    "MCP_AUTH_TOKEN": "@mcp_auth_token"
  }
}
```

### 10. Claude Desktop Configuration

After deployment, users configure it like:
```json
{
  "mcpServers": {
    "hevy-remote": {
      "url": "https://hevy-mcp.outtram.com/sse",
      "transport": "sse",
      "headers": {
        "Authorization": "Bearer YOUR_MCP_AUTH_TOKEN"
      }
    }
  }
}
```

## Implementation Steps

1. **Initialize Project**
   - Create package.json with required dependencies
   - Set up TypeScript configuration
   - Create project structure

2. **Implement Hevy API Client**
   - Create typed client for Hevy API
   - Handle authentication
   - Implement error handling and retries

3. **Build Analysis Logic**
   - Port muscle group mapping from Python
   - Implement recovery calculation
   - Create workout recommendation algorithm

4. **Implement MCP Server**
   - Use @modelcontextprotocol/sdk
   - Implement SSE transport
   - Register all tools
   - Handle tool calls

5. **Create Express/Fastify Server**
   - Set up SSE endpoint
   - Add health check
   - Configure security middleware
   - Add rate limiting

6. **Testing**
   - Test each tool individually
   - Test with Claude Desktop
   - Verify security measures

7. **Documentation**
   - README with setup instructions
   - API documentation for tools
   - Deployment guide
   - Claude Desktop configuration example

## Key Dependencies

```json
{
  "dependencies": {
    "@modelcontextprotocol/sdk": "^0.5.0",
    "express": "^4.18.0",
    "axios": "^1.6.0",
    "dotenv": "^16.0.0",
    "helmet": "^7.0.0",
    "express-rate-limit": "^7.0.0",
    "cors": "^2.8.5"
  },
  "devDependencies": {
    "@types/express": "^4.17.0",
    "@types/node": "^20.0.0",
    "typescript": "^5.3.0",
    "tsx": "^4.0.0",
    "nodemon": "^3.0.0"
  }
}
```

## Success Criteria

✅ Server runs and accepts SSE connections
✅ All MCP tools work correctly
✅ Hevy API integration successful
✅ Recovery analysis produces accurate results
✅ Recommendations are intelligent and helpful
✅ Secure and production-ready
✅ Deployable to Vercel or similar platforms
✅ Works with Claude Desktop
✅ Clear documentation for setup and usage

## Reference Materials

- MCP Protocol: https://modelcontextprotocol.io/
- MCP SDK: https://github.com/modelcontextprotocol/typescript-sdk
- Hevy API: https://api.hevyapp.com/docs/
- Existing hevy-mcp (stdio version): https://github.com/chrisdoc/hevy-mcp

## Additional Context

See CURSOR_MCP_CONTEXT.md in this repo for:
- Current implementation details
- Existing analysis logic
- Muscle group mappings
- Recovery calculations

---

## Start Here

Begin by creating the package.json and project structure, then implement the MCP server with SSE transport. Focus on getting the basic MCP protocol working first, then add the Hevy-specific tools and analysis logic.

Let me know if you need clarification on any part of this implementation!
