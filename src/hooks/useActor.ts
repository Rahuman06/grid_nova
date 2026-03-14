import { EnergyActor } from "../lib/actor";

const actor = new EnergyActor();

export function useActor() {
  return {
    actor,
    isFetching: false,
  };
}