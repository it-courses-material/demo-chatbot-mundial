"use client";

import { CopilotPopup } from "@copilotkit/react-ui";

export default function Home() {
  return (
    <div className="flex flex-col flex-1 items-center justify-center bg-gradient-to-br from-blue-900 via-blue-800 to-blue-600 font-sans min-h-screen">
      <main className="flex flex-1 w-full flex-col items-center justify-center p-8">
        <div className="text-center max-w-2xl">
          <h1 className="text-5xl font-bold text-white mb-6 drop-shadow-lg">
            🏆 Chatbot Mundial
          </h1>
          <p className="text-xl text-blue-100 mb-8 leading-relaxed">
            Tu asistente virtual para todo lo relacionado con la Copa del Mundo.
            <br />
            Consulta sobre historia, equipos, jugadores, estadísticas y más.
          </p>
          <div className="flex flex-wrap justify-center gap-4 text-sm text-blue-200">
            <span className="bg-white/10 px-4 py-2 rounded-full">📅 Historia del Mundial</span>
            <span className="bg-white/10 px-4 py-2 rounded-full">⚽ Equipos y Jugadores</span>
            <span className="bg-white/10 px-4 py-2 rounded-full">🏅 Estadísticas</span>
            <span className="bg-white/10 px-4 py-2 rounded-full">🌍 Sedes Mundiales</span>
          </div>
        </div>
      </main>

      <CopilotPopup
        labels={{
          modalHeaderTitle: "🏆 Chatbot Mundial",
          chatInputPlaceholder: "Pregunta sobre el mundial...",
        }}
        className="[&>.copilot-modal]:w-[400px] [&>.copilot-modal]:h-[500px]"
      />
    </div>
  );
}
