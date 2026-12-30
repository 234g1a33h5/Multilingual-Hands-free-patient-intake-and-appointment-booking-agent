"""Optional LiveKit adapter. Requires LiveKit and OpenAI credentials."""
import asyncio
from dotenv import load_dotenv
load_dotenv()
from livekit import agents
from livekit.agents import Agent, AgentSession, RunContext, function_tool
from livekit.plugins import openai
from agent import workflow

class IntakeVoiceAgent(Agent):
    def __init__(self):
        super().__init__(instructions="You are a demo intake receptionist. For every patient message call intake_turn, and read its response faithfully. Never diagnose or promise actual bookings. Use fictional data only. Never call the tool with CONFIRM unless the user explicitly says CONFIRM.")
        self.state = {}

    @function_tool
    async def intake_turn(self, context: RunContext, patient_message: str):
        """Process the patient's own latest words through the intake workflow."""
        self.state = await asyncio.to_thread(workflow.invoke, {**self.state, "message": patient_message})
        return self.state["response"]

async def entrypoint(ctx: agents.JobContext):
    await ctx.connect()
    session = AgentSession(llm=openai.realtime.RealtimeModel())
    await session.start(room=ctx.room, agent=IntakeVoiceAgent())
    await session.generate_reply(instructions="Welcome the user to the synthetic demo and request fictional details.")

if __name__ == "__main__":
    agents.cli.run_app(agents.WorkerOptions(entrypoint_fnc=entrypoint))
